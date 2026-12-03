from odoo import http
from odoo.http import request


class BiblioSite(http.Controller):

    @http.route('/livres', auth='public', website=True)
    def livres(self, **kw):
        books = request.env['biblio.web.book'].sudo().search([
            ('is_published', '=', True)
        ])
        return request.render('biblio_site.books_list', {'books': books})

    @http.route('/livres/<int:book_id>', auth='public', website=True)
    def livre(self, book_id, **kw):
        book = request.env['biblio.web.book'].sudo().search([
            ('id', '=', book_id),
            ('is_published', '=', True)
        ], limit=1)

        if not book:
            return request.not_found()

        return request.render('biblio_site.book_detail', {'book': book})
