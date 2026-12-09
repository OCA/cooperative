# SPDX-FileCopyrightText: 2025 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later


def migrate(cr, version):
    # remove temp columns after l10n modules used them to map the previous values
    cr.execute("ALTER TABLE res_partner DROP COLUMN IF EXISTS legal_form_deprecated")
    cr.execute(
        "ALTER TABLE subscription_request DROP COLUMN IF EXISTS company_type_deprecated"
    )
