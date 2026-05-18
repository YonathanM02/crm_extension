# -*- coding: utf-8 -*-
{
   	
  'name': 'CRM Extension',
  'version': '18.0.1.0.0',
  'summary': 'Extension personalizada para el modulo CRM ODOO V18',
  'category': 'Sales/CRM',
  'author': 'Yonathan Joseph Mogollon Duran',
  'depends': ['crm'],
  'data': [
    'views/crm_order_view.xml',
  ],
  'demo':[
    'data/demo_data.xml',
  ],

  'installable': True,
  'application': False,
  'auto_install': False,
  'license': 'LGPL-3',
}
