# -*- coding: utf-8 -*-
{
    'name': "karting_javi_victor",

    'summary': """
        Short (1 phrase/line) summary of the module's purpose, used as
        subtitle on modules listing or apps.openerp.com""",

    'description': """
        Long description of module's purpose
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    'category': 'Uncategorized',
    'installable': True,
    'auto_install': False,
    'version': '0.1',

    'depends': ['base', 'website'],

    'data': [
        'security/ir.model.access.csv',
        'views/karting_race_view.xml',
        'views/karting_circuit_view.xml',
        'views/karting_participant_view.xml',
        'views/karting_sale_view.xml',  
        'report/report_karting_race.xml',
        'report/report_karting_race_templates.xml',
        'report/report_karting_sale.xml',
        'report/report_karting_sale_template.xml',
        'data/karting_race_sequence.xml',
        'data/karting_sale_sequence.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
}
