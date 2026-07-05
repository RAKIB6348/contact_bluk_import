# -*- coding: utf-8 -*-
# from odoo import http


# class ContactBlukImport(http.Controller):
#     @http.route('/contact_bluk_import/contact_bluk_import', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/contact_bluk_import/contact_bluk_import/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('contact_bluk_import.listing', {
#             'root': '/contact_bluk_import/contact_bluk_import',
#             'objects': http.request.env['contact_bluk_import.contact_bluk_import'].search([]),
#         })

#     @http.route('/contact_bluk_import/contact_bluk_import/objects/<model("contact_bluk_import.contact_bluk_import"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('contact_bluk_import.object', {
#             'object': obj
#         })

