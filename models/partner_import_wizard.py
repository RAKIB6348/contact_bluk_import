# -*- coding: utf-8 -*-
import base64
import io
from freetype import filename
from openpyxl import load_workbook

from odoo import models, fields, api


class PartnerImportWizard(models.TransientModel):
    _name = 'partner.import.wizard'
    _description = 'Partner Import Wizard'

    file = fields.Binary(required=True)
    filename = fields.Char()

    def action_import_file(self):

        file_name = base64.b64decode(self.file)
        workbook = load_workbook(filename=io.BytesIO(file_name))
        sheet = workbook.active
        print(sheet)
        headers = []
        for cell in sheet[1]:
            headers.append(str(cell.value).strip().lower())
        print(headers)

        rows = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            rows.append(dict(zip(headers, row)))
            print(row)


        Partner = self.env['res.partner']
        Country = self.env['res.country']

        for row in rows:
            country = False
            if row.get('country'):
                # Use one country only because an ilike match can return multiple records.
                country = Country.search([('name', 'ilike', row.get('country'))], limit=1)
            values = {
                'name': row.get('name'),
                'city': row.get('city'),
                'phone': row.get('phone'),
                'email': row.get('email'),
                'street': row.get('street'),
                'country_id' : country.id if country else None,
            }
            partner = Partner.search([('email', '=', row.get('email'))])

            if partner:
                partner.write(values)
            else:
                partner.create(values)

        return True