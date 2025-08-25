from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,PasswordField,EmailField,SelectField
from wtforms.validators import DataRequired,Length,Email

class RegisterForm(FlaskForm):
    username = StringField('Username',validators=[DataRequired(),Length(min=3,max=10)])
    email = EmailField('Email',validators=[DataRequired(),Email()])
    password = PasswordField('Password',validators=[DataRequired(),Length(min=8,max=15,message="Enter at least 8 characters")])
    submit = SubmitField()

class LoginForm(FlaskForm):
    username = StringField('Username',validators=[DataRequired(),Length(min=3,max=10)])
    password = PasswordField('Password',validators=[DataRequired(),Length(min=8,max=15,message="Enter at least 8 characters")])
    submit = SubmitField()

class BookForm(FlaskForm):
    title = StringField('Title',validators=[DataRequired(),Length(min=2,max=100)])
    author = StringField('Author',validators=[DataRequired(),Length(min=3,max=100)])
    status = SelectField('Status',choices=[('Unread','Unread'),('Read','Read')],default='Unread')
    submit = SubmitField()

