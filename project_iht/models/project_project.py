from odoo import models, api, fields, _
from odoo.exceptions import ValidationError, UserError

class Project(models.Model):
    _inherit = "project.project"

    lokasi = fields.Text("Lokasi")
    source_aplikasi = fields.Text("Source Aplikasi")
    pekerja_ids = fields.One2many("daftar.pekerja","project_id")

# - lokasi_proyek (text),
# - source_aplikasi_pendukung(url),
# - daftar_perkerja_remote(json)
class daftarPekerja(models.Model):
    _name = "daftar.pekerja"

    pekerja_id = fields.Many2one('res.partner', string='Pekerja')
    project_id = fields.Many2one('project.project', string='Project')