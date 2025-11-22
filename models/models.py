from odoo import models,fields,api
from odoo.exceptions import UserError,ValidationError
from datetime import date,datetime

class Student(models.Model):
	_name = "school.student"

	# _sql_constraints = [
	# ('name_uniq', 'unique (name)', _('The name must be unique!')),
	# ]

	name = fields.Char(required=True)
	phone = fields.Char()
	desc = fields.Text()
	cv = fields.Html()
	birthdate = fields.Date()
	# age = fields.Integer(compute="_cal_age",store=True)
	# age2 = fields.Integer()
	register_date = fields.Datetime()
	paid = fields.Boolean()
	image = fields.Binary()
	fees = fields.Float()
	number = fields.Integer()
	state = fields.Selection([
		('draft','Draft'),
		('study','Study'),
		('graduate','Graduate')
	],default="draft")
	classroom = fields.Many2one("school.classroom")
	subjects = fields.Many2many("school.subject")

	def register(self):
		for rec in self:
			rec.state = "study"
			# self.env["sale.order"].create({
			# 	"partner_id":"12"
			# 	"note":"rec.name"
			# })

			# orders = self.env["sale.order"].search([('name','=','S00029')])
			# if order in orders :
			# 	order.write({
			# 		"note":"Test 1"
			# 	})

			# orders.unlink

	def graduate(self):
		for rec in self:
			rec.state = "graduate"


	# @api.constrains
	# def name_uniq(self):
	# 	if self.name == "Ali Grade 1":
	# 		raise UserError("This Student already exist!!")

	# @api.depends("birthdate")
	# def _cal_age(self):
	# 	if self.birthdate:
	# 		today = date.today()
	# 		self.age = today.year - self.birthdate.year
	# 	else:
	# 		self.age = 0

	# @api.onchange("birthdate")
	# def _onchange_cal_age(self):
	# 	if self.birthdate:
	# 		today = date.today()
	# 		self.age2 = today.year - self.birthdate.year
	# 	else:
	# 		self.age2 = 0

	# @api.model
	# def create(self,vals):

	# 	vals["name"] = vals["name"] + "Grade 1"
	# 	raise UserError(vals["birthdate"])
	# 	vals contains raw data that can not be cal
	# 	no metadata
	# 	student_id = super(Student,self).create(vals)
	# 	student_id contains the data as python data types and you can cal
	# 	there is neta data
	# 	raise UserError(str(student_id.birthdate))
	# 	return student_id

	# @api.multi v13
	# def write(self,vals):

	# 	# self has the old python objects data
	# 	# vals has the new raw data

	# 	if "state" in vals:
	# 	raise UserError("New State: "vals["state"]+"\n Old State: "+str(self.state))
	# 	return super(Student,self).write(vals)

	# def unlink(self):

	# 	if self.state == "study" or self.paid:
	# 		raise UserError("This student is registed and you can't delete it")

	# 	return super(Student,self).unlink()


class Teacher(models.Model):
	_inherit = "hr.employee"

	supervisor_room = fields.Many2one("school.classroom")
	subjects = fields.One2many("school.subject","teacher")

class Subjects(models.Model):
	_name = "school.subject"

	name = fields.Char()
	teacher = fields.Many2one("hr.employee")

class ClassRooms(models.Model):
	_name = "school.classroom"

	name = fields.Char()
	students = fields.One2many("school.student","classroom")