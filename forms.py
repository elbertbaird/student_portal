from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, SubmitField
from wtforms.validators import DataRequired, Optional

class StudentForm(FlaskForm):
    first_name = StringField('First name', validators=[DataRequired()])
    last_name = StringField('Last name', validators=[DataRequired()])
    grade_level = StringField('Grade level', validators=[Optional()])
    gpa = FloatField('GPA', validators=[Optional()])
    submit = SubmitField('Save')
