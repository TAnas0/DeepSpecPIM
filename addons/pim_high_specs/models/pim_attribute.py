from odoo import models, fields

class PimAttribute(models.Model):
    _name = 'pim.attribute'
    _description = 'PIM Technical Attribute Definition'

    name = fields.Char(string="Attribute Name", required=True)
    code = fields.Char(string="Technical Code", help="Used as the JSON key")
    value_type = fields.Selection([
        ('char', 'Text'),
        ('float', 'Numeric'),
        ('boolean', 'Toggle (Yes/No)'),
        ('selection', 'Dropdown')
    ], default='char', required=True)
    
    # For 'selection' types, we'd add another model for options later
