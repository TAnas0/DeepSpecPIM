from odoo import models, fields


class PimTemplate(models.Model):
    _name = 'pim.template'
    _description = 'PIM Specification Template'

    name = fields.Char(string="Template Name", required=True)
    attribute_ids = fields.Many2many('pim.attribute', string="Attributes")