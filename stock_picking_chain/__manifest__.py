# SPDX-License-Identifier: LicenseRef-Projet-Proprietary
#
# Copyright (c) 2025 Projet İş Çözümleri Limited Şirketi
#
# This file is part of a proprietary Odoo addon.
# Use of this file is governed by the LICENSE file included
# in the root of this repository.
{
    'name': 'Stock Picking Chain',
    'version': '1.0',
    'license': 'Other proprietary',
    'category': 'Inventory',
    'summary': 'Partner propagation on chained transfers and batch grouping by source batch',

    'author': 'Projet İş Çözümleri Ltd. Şti.',

    'depends': [
        'stock_picking_batch',
    ],

    'data': [
        'views/stock_picking_type_views.xml',
    ],
    'maintainer': 'Projet İş Çözümleri Ltd. Şti.',
    'sequence': 1453,
    'installable': True,
    'application': False,
    'auto_install': False,

    'website': 'https://projet.solutions',
}
