from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField
from wtforms.validators import DataRequired

class ReflectionForm(FlaskForm):
    reflection = TextAreaField('What did you study today?',
                                validators=[DataRequired()],
                                render_kw={"rows": 6, "placeholder": "e.g. Flask routes, database models, JS timer logic..."})
    submit = SubmitField('Save Reflection')
