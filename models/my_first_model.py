
from odoo import models, fields

class MyFirstModel(models.Model) :
    _name = "my.first.model"
    _description =  "My first model developed from odoo..."

    my_first_field_int = fields.Integer(
        string="Int Number",
        #required=True,
        #readonly=True,
        default=0,
        help="This field is used to..." # descricao para dar um help no user
        # groups = # permissoes
        #store=True, # para permitir salvar no banco de dados
        #compute="compute_calc_field" # to specify that the field’s value is dynamically calculated by a method, rather than being directly stored in the database or set manually
    )

    choose = fields.Boolean(
        string="first boolean field",
        default=True,
        help="This fields you might..."
    )

    float_field = fields.Float(
        string="Float Field",
        digits={12,5}
    )

    name = fields.Char(
        string="Your Name",
        required=True,
        translate=True, # para traduzir em outras línguas
        # index= True # para pesquisa de um registro na DB, mas geralmente é utilizado o "ID"
        size=100 # define quantidade de caracteres, por default ele já usa 255 caracteres
    )

    description = fields.Text(
        string="Description"
    )

    type = fields.Selection(
        [('active','Ativo'),('inactive','Inativo'),('pending','Pendente')],
        string="Selection"
    )



    sale_order_id = fields.Many2one(
        'sale.order', # tabela que ela irá se relacionar
        string="Pedido de Vendas",
        ondelete="cascade", # cascade, set null, restrict, no action
    )
first_model_ids = fields.One2many(
        'meu.primeiro.modelo.linha',
        'sale_order_id',
        string="Field one2Many",

    )

    # def compute_calc_field(self):
     #   self.my_first_field_int = 12
