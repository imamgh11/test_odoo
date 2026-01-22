{
    'name'          : "Project IHT",
    'version'       : "1.0.0",
    'depends'       : ['base','project', 'sale'],
    'category'      : 'Project Task',
    'author'        : "Imam Ghozali",
    'description'   : """
        Odoo Test
    """,
    'data'          : [
        
        # Views
        'views/project_iht.xml',
        'security/ir.model.access.csv'
       
    ],
    
    'application': False,
}