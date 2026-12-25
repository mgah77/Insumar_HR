# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{ 'name': 'RRHH Insumar',
'summary': "RRHH",
'author': "Mauricio Gah",
'license': "AGPL-3",
'application': "True",
'version': "2.5",
'data': ['security/ir.model.access.csv',    
         'security/groups.xml',
         'views/menu.xml',
         'views/employee.xml',
         'views/prestamo.xml',
         'views/hr_leave_views.xml',
         'views/sueldos.xml',
         'views/hr_leave_accrual_views.xml',
         'views/hr_leave_allocation.xml',
         'data/cron_administrativos.xml',
         'data/cron_progresivos.xml'        
],

'depends': ['base' , 'contacts' , 'hr' ,'hr_holidays'],
'installable': True,
'application': True,
}
