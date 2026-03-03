# # -*- coding: utf-8 -*-
# from odoo import models, fields, api
# import requests
# import json
# from datetime import datetime

# class ProjectTaskChecklist(models.Model):
#     _name = 'project.task.checklist'
#     _description = 'Checklist chi tiết cho nhiệm vụ'

#     name = fields.Char(string='Nội dung kiểm tra', required=True)
#     is_done = fields.Boolean(string='Hoàn thành', default=False)
#     employee_id = fields.Many2one('res.users', string='Người thực hiện')
#     date_deadline = fields.Date(string='Hạn chót')
#     task_id = fields.Many2one('project.task', string='Nhiệm vụ', ondelete='cascade')

# class ProjectInherit(models.Model):
#     _inherit = 'project.project'

#     loai_du_an = fields.Selection([
#         ('phan_mem', 'Phát triển Phần mềm'),
#         ('phat_trien', 'Phát triển kế hoạch'),
#         ('tiec_cuoi_nam', 'Tiệc cuối năm'),
#         ('bao_tri', 'Bảo trì hệ thống'),
#         ('tu_van', 'Tư vấn giải pháp')
#     ], string='Loại hình dự án', default='phan_mem')

#     trang_thai_du_an = fields.Selection([
#         ('moi', 'Mới tạo'),
#         ('dang_lam', 'Đang thực hiện'),
#         ('hoan_thanh', 'Đã hoàn thành'),
#         ('tam_dung', 'Tạm dừng')
#     ], string='Trạng thái dự án', default='moi')

#     ngan_sach_du_kien = fields.Float(string='Ngân sách dự kiến ($)')
#     ngan_sach_thuc_te = fields.Float(string='Ngân sách đã chi ($)')
#     phan_tram_ngan_sach = fields.Float(string='% Ngân sách đã dùng', compute='_compute_ngan_sach', store=True)

#     @api.depends('ngan_sach_du_kien', 'ngan_sach_thuc_te')
#     def _compute_ngan_sach(self):
#         for record in self:
#             if record.ngan_sach_du_kien > 0:
#                 record.phan_tram_ngan_sach = (record.ngan_sach_thuc_te / record.ngan_sach_du_kien) * 100
#             else:
#                 record.phan_tram_ngan_sach = 0

# class TaskInherit(models.Model):
#     _inherit = 'project.task'

#     checklist_ids = fields.One2many('project.task.checklist', 'task_id', string='Checklist')
#     progress_ai = fields.Float(string='Tiến độ AI (%)', compute='_compute_progress_ai', store=True)
#     ai_status_report = fields.Html(string='Báo cáo AI')

#     @api.depends('checklist_ids.is_done')
#     def _compute_progress_ai(self):
#         for task in self:
#             total = len(task.checklist_ids)
#             done = len(task.checklist_ids.filtered(lambda c: c.is_done))
#             task.progress_ai = (done / total * 100) if total > 0 else 0

#     def action_ask_ai_v2(self):
#         api_key = "AIzaSyD1Mt-DweR9JdMBqdOpF59CLc-Y1lp3-EU"
    
#         url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
        
#         for task in self:
#             now_str = datetime.now().strftime("%H:%M:%S")
#             prompt = f"""
#                 Phân tích nhiệm vụ: {task.name}.
#                 Tiến độ hiện tại: {task.progress_ai}%.
#                 Trả về HTML thuần.
#                 KHÔNG dùng markdown.
#                 KHÔNG dùng ```html.
#                 KHÔNG dùng thẻ <p>.
#                 KHÔNG dùng thẻ <br>."""
#             payload = {"contents": [{"parts": [{"text": prompt}]}]}
            
#             try:
#                 print(f"--- ĐANG GỌI GEMINI CHO: {task.name} ---")
#                 response = requests.post(url, json=payload, timeout=60)
                
#                 if response.status_code == 200:
#                     result = response.json()
#                     if 'candidates' in result and result['candidates']:
#                         ai_text = result['candidates'][0]['content']['parts'][0]['text']
                        
#                         # Ghi thẳng vào Database để chắc chắn nạp dữ liệu
#                         self.env.cr.execute("UPDATE project_task SET ai_status_report = %s WHERE id = %s", (ai_text, task.id))
#                         self.env.cr.commit()
#                         task.invalidate_cache(fnames=['ai_status_report'])
#                         print(f"--- THÀNH CÔNG LÚC {now_str} ---")
#                 else:
#                     print(f"STATUS CODE: {response.status_code}")
#                     print(f"RESPONSE TEXT: {response.text}")
#             except Exception as e:
#                 print(f"--- LỖI HỆ THỐNG: {str(e)} ---")
        

#         return {
#             'type': 'ir.actions.client',
#             'tag': 'display_notification',
#             'params': {
#                 'title': 'AI Assistant',
#                 'message': 'Đã cập nhật báo cáo!',
#                 'type': 'success',
#                 'sticky': False,
#             }
#         }


from odoo import models, fields, api
import requests
import json
from datetime import datetime

class ProjectTaskChecklist(models.Model):
    _name = 'project.task.checklist'
    _description = 'Checklist chi tiết cho nhiệm vụ'

    name = fields.Char(string='Nội dung kiểm tra', required=True)
    is_done = fields.Boolean(string='Hoàn thành', default=False)
    employee_id = fields.Many2one('res.users', string='Người thực hiện')
    date_deadline = fields.Date(string='Hạn chót')
    task_id = fields.Many2one('project.task', string='Nhiệm vụ', ondelete='cascade')

class ProjectInherit(models.Model):
    _inherit = 'project.project'

    loai_du_an = fields.Selection([
        ('phan_mem', 'Phát triển Phần mềm'),
        ('phat_trien', 'Phát triển kế hoạch'),
        ('tiec_cuoi_nam', 'Tiệc cuối năm'),
        ('bao_tri', 'Bảo trì hệ thống'),
        ('tu_van', 'Tư vấn giải pháp')
    ], string='Loại hình dự án', default='phan_mem')

    trang_thai_du_an = fields.Selection([
        ('moi', 'Mới tạo'),
        ('dang_lam', 'Đang thực hiện'),
        ('hoan_thanh', 'Đã hoàn thành'),
        ('tam_dung', 'Tạm dừng')
    ], string='Trạng thái dự án', default='moi')

    ngan_sach_du_kien = fields.Float(string='Ngân sách dự kiến ($)')
    ngan_sach_thuc_te = fields.Float(string='Ngân sách đã chi ($)')
    phan_tram_ngan_sach = fields.Float(string='% Ngân sách đã dùng', compute='_compute_ngan_sach', store=True)

    @api.depends('ngan_sach_du_kien', 'ngan_sach_thuc_te')
    def _compute_ngan_sach(self):
        for record in self:
            if record.ngan_sach_du_kien > 0:
                record.phan_tram_ngan_sach = (record.ngan_sach_thuc_te / record.ngan_sach_du_kien) * 100
            else:
                record.phan_tram_ngan_sach = 0

class TaskInherit(models.Model):
    _inherit = 'project.task'

    checklist_ids = fields.One2many('project.task.checklist', 'task_id', string='Checklist')
    progress_ai = fields.Float(string='Tiến độ AI (%)', compute='_compute_progress_ai', store=True)
    ai_status_report = fields.Html(string='Báo cáo AI')
    
    # Thêm fields mới
    days_left = fields.Integer(string="Số ngày còn lại", compute="_compute_days_left")
    priority_status = fields.Selection([
        ('normal', 'An toàn'),
        ('warning', 'Cận hạn'),
        ('danger', 'Trễ hạn')
    ], string="Trạng thái rủi ro", compute="_compute_days_left")

    @api.depends('checklist_ids.is_done')
    def _compute_progress_ai(self):
        for task in self:
            total = len(task.checklist_ids)
            done = len(task.checklist_ids.filtered(lambda c: c.is_done))
            task.progress_ai = (done / total * 100) if total > 0 else 0

    @api.depends('checklist_ids.date_deadline', 'checklist_ids.is_done')
    def _compute_days_left(self):
        for task in self:
            today = datetime.now().date()
            min_days = 999
            for line in task.checklist_ids:
                if line.date_deadline and not line.is_done:
                    delta = (line.date_deadline - today).days
                    if delta < min_days:
                        min_days = delta
            
            task.days_left = min_days if min_days != 999 else 0
            if task.days_left < 0:
                task.priority_status = 'danger'
            elif task.days_left <= 3:
                task.priority_status = 'warning'
            else:
                task.priority_status = 'normal'

    def action_ask_ai_v2(self):
        api_key = "AIzaSyD1Mt-DweR9JdMBqdOpF59CLc-Y1lp3-EU"
       
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
        
        for task in self:
            now_str = datetime.now().strftime("%H:%M:%S")
            checklist_data = ""
            for line in task.checklist_ids:
                status = "Xong" if line.is_done else "Chưa xong"
                checklist_data += f"- {line.name} (Hạn: {line.date_deadline}, Trạng thái: {status})\n"

            risk_text = "Cực kỳ nguy hiểm (Đã quá hạn)" if task.priority_status == 'danger' else "Cần chú ý gấp"
            
            prompt = f"""
                Hôm nay là {datetime.now().strftime('%d/%m/%Y')}.
                Dự án: {task.name}. Tiến độ: {task.progress_ai}%.
                Cảnh báo rủi ro: {risk_text}. Số ngày đến hạn chót kế tiếp: {task.days_left} ngày.
                Danh sách công việc:
                {checklist_data}
                
                Yêu cầu:
                1. Phân tích các việc sắp trễ hoặc đã quá hạn.
                2. Đưa ra hướng giải quyết và phát triển để hoàn thành đúng hạn.
                3. Trình bày bằng HTML đẹp, dùng màu đỏ (color:red) cho các cảnh báo quá hạn.
                4. Tuyệt đối KHÔNG dùng markdown ```html hay ```.
            """
            
            payload = {"contents": [{"parts": [{"text": prompt}]}]}
            
            try:
                print(f"--- ĐANG GỌI GEMINI CHO: {task.name} ---")
                response = requests.post(url, json=payload, timeout=60)
                if response.status_code == 200:
                    result = response.json()
                    if 'candidates' in result and result['candidates']:
                        ai_text = result['candidates'][0]['content']['parts'][0]['text']
                        ai_text = ai_text.replace('```html', '').replace('```', '').strip()
                        
                        # self.env.cr.execute("UPDATE project_task SET ai_status_report = %s WHERE id = %s", (ai_text, task.id))
                        # self.env.cr.commit()
                        # task.invalidate_cache(fnames=['ai_status_report'])

                        # Dùng lệnh write để Odoo tự cập nhật giao diện ngay lập tức
                        task.write({'ai_status_report': ai_text})

                        
                        print(f"--- THÀNH CÔNG LÚC {now_str} ---")
                else:
                    print(f"LỖI API: {response.status_code}")
            except Exception as e:
                print(f"--- LỖI HỆ THỐNG: {str(e)} ---")

        # return {
        #     'type': 'ir.actions.client',
        #     'tag': 'display_notification',
        #     'params': {
        #         'title': 'AI Assistant',
        #         'message': 'Đã cập nhật báo cáo và phân tích rủi ro!',
        #         'type': 'success',
        #         'sticky': False,
        #     }
        # }

        return {
                'type': 'ir.actions.client',
                'tag': 'reload',
                }
    
# Tính năng mới: Tự động sinh checklist từ AI dựa trên tên nhiệm vụ

    def action_generate_checklist_ai(self):
        api_key = "AIzaSyD1Mt-DweR9JdMBqdOpF59CLc-Y1lp3-EU"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"

        for task in self:
            prompt = f"""
                Nhiệm vụ chính là: {task.name}.
                Hãy liệt kê 5 bước thực hiện ngắn gọn cho nhiệm vụ này.
                Lưu ý: Chỉ trả về tên các bước, mỗi bước trên một dòng. Không đánh số, không thêm văn bản thừa.
            """
            payload = {"contents": [{"parts": [{"text": prompt}]}]}
            
            try:
                response = requests.post(url, json=payload, timeout=30)
                if response.status_code == 200:
                    result = response.json()
                    if 'candidates' in result:
                        raw_text = result['candidates'][0]['content']['parts'][0]['text']
                        # Dọn rác markdown nếu AI lỡ tay thêm vào
                        raw_text = raw_text.replace('```', '').strip()
                        lines = [l.strip() for l in raw_text.split('\n') if l.strip()]
                        
                        for line in lines[:5]:
                            # Tạo bản ghi mới vào bảng checklist
                            self.env['project.task.checklist'].create({
                                'name': line,
                                'task_id': task.id,
                                'date_deadline': fields.Date.today(),
                            })
            except Exception as e:
                print(f"Lỗi sinh checklist: {str(e)}")
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }
    