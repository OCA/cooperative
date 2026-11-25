# SPDX-FileCopyrightText: 2025 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later

import odoo.tests
from odoo.tools import mute_logger

from odoo.addons.account_payment.tests.common import AccountPaymentCommon
from odoo.addons.payment.tests.http_common import PaymentHttpCommon

from .cooperator_test_mixin import CooperatorTestMixin


@odoo.tests.tagged("-at_install", "post_install")
class PortalPaymentCase(AccountPaymentCommon, PaymentHttpCommon, CooperatorTestMixin):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.user.groups_id |= cls.env.ref("cooperator.cooperator_group_manager")
        cls.set_up_cooperator_test_data()

    def test_portal_payment(self):
        self.subscription_request_1.validate_subscription_request()
        invoice = self.subscription_request_1.capital_release_request
        access_token = invoice._portal_ensure_token()
        route = f"/invoice/transaction/{invoice.id}"
        url = self._build_url(route)
        data = {
            "provider_id": self.provider.id,
            "payment_method_id": self.payment_method_id,
            "token_id": None,
            "amount": 75,
            "flow": "direct",
            "tokenization_requested": False,
            "landing_route": (
                f"/my/capital_release_requests/{invoice.id}"
                f"?access_token={access_token}"
            ),
            "access_token": access_token,
        }
        with mute_logger("odoo.addons.payment.models.payment_transaction"):
            processing_values = self.make_jsonrpc_request(url, data)
        tx_sudo = self._get_tx(processing_values["reference"])
        self.assertEqual(invoice.transaction_ids, tx_sudo)
        tx_sudo._set_done()
        tx_sudo._post_process()
        self.assertEqual(invoice.payment_state, "paid")
        partner = self.subscription_request_1.partner_id
        self.assertTrue(partner.member)
