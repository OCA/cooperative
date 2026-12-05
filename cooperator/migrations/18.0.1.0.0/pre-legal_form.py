# SPDX-FileCopyrightText: 2025 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later


def migrate(cr, version):
    # temp columns to keep the values of legal_form after we removed it
    cr.execute(
        """
        SELECT table_name FROM information_schema.columns
        WHERE (table_name, column_name) IN (
            ('res_partner', 'legal_form'),
            ('subscription_request', 'company_type')
        )
        """
    )
    tables = {row[0] for row in cr.fetchall()}
    if "res_partner" in tables:
        cr.execute(
            "ALTER TABLE res_partner RENAME COLUMN legal_form TO legal_form_deprecated"
        )
    if "subscription_request" in tables:
        cr.execute(
            "ALTER TABLE subscription_request "
            "RENAME COLUMN company_type TO company_type_deprecated"
        )
