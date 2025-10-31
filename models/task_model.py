from odoo import models, fields, api
from datetime import date

class Task(models.Model):
    _name = 'task.manager'
    _description = 'Task Manager'
    _order = 'priority desc, deadline asc, id desc'

    name = fields.Char(string='Tên công việc', required=True)
    description = fields.Text(string='Mô tả')
    assigned_to = fields.Many2one('res.users', string='Người phụ trách', ondelete='set null')
    deadline = fields.Date(string='Hạn chót')
    priority = fields.Selection([
        ('low', 'Thấp'),
        ('medium', 'Trung bình'),
        ('high', 'Cao')
    ], string='Mức độ ưu tiên', default='medium')
    state = fields.Selection([
        ('todo', 'To do'),
        ('in_progress', 'In Progress'),
        ('done', 'Done')
    ], string='Trạng thái', default='todo', required=True, index=True)
    progress = fields.Integer(string='Tiến độ (%)', default=0)
    create_date = fields.Datetime(string='Ngày tạo', readonly=True)
    write_date = fields.Datetime(string='Ngày sửa', readonly=True)

    # Constraints / onchange to keep progress consistent with state
    @api.onchange('state')
    def _onchange_state(self):
        for rec in self:
            if rec.state == 'todo':
                rec.progress = 0
            elif rec.state == 'in_progress':
                # keep existing progress if already >0, else set to 50
                if not rec.progress or rec.progress < 10:
                    rec.progress = 50
            elif rec.state == 'done':
                rec.progress = 100

    # Actions to change state
    def action_start(self):
        for task in self:
            task.state = 'in_progress'
            if task.progress < 50:
                task.progress = 50

    def action_done(self):
        for task in self:
            task.state = 'done'
            task.progress = 100

    # Small helper to compute overdue
    def is_overdue(self):
        today = date.today()
        return any(t.deadline and t.deadline < today and t.state != 'done' for t in self)
