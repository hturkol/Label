# SPDX-License-Identifier: LicenseRef-Projet-Proprietary
#
# Copyright (c) 2025 Projet İş Çözümleri Limited Şirketi
#
# This file is part of a proprietary Odoo addon.
# Use of this file is governed by the LICENSE file included
# in the root of this repository.
from odoo import models, fields, api
from odoo.fields import Domain


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    source_batch_id = fields.Many2one(
        'stock.picking.batch', string='Source Batch',
        compute='_compute_source_batch_id', store=True, copy=False, index=True,
        check_company=True,
        help="Batch transfer that generated this transfer, if any.")

    @api.depends('move_ids.move_orig_ids.picking_id.batch_id')
    def _compute_source_batch_id(self):
        for picking in self:
            batches = picking.move_ids.move_orig_ids.picking_id.batch_id
            picking.source_batch_id = batches if len(batches) == 1 else False

    def _get_possible_batches_domain(self):
        domain = super()._get_possible_batches_domain()
        if self.picking_type_id.batch_group_by_source_batch:
            domain &= Domain('picking_ids.source_batch_id', '=', self.source_batch_id.id)
        return domain

    def _get_possible_pickings_domain(self):
        domain = super()._get_possible_pickings_domain()
        if self.picking_type_id.batch_group_by_source_batch:
            domain &= Domain('source_batch_id', '=', self.source_batch_id.id)
        return domain

    def _get_auto_batch_description(self):
        description = super()._get_auto_batch_description()
        if self.picking_type_id.batch_group_by_source_batch and self.source_batch_id:
            description = f"{description}, {self.source_batch_id.name}" if description else self.source_batch_id.name
        return description
