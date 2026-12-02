from flask_wtf import FlaskForm
from wtforms import Form, StringField, DateField, SelectField, SubmitField, FormField
from wtforms.validators import DataRequired, NumberRange, Length, Disabled

US_STATES = [
    ('', 'Select a state...'),
    ('AL', 'Alabama'), ('AK', 'Alaska'), ('AZ', 'Arizona'), ('AR', 'Arkansas'),
    ('CA', 'California'), ('CO', 'Colorado'), ('CT', 'Connecticut'), ('DE', 'Delaware'),
    ('FL', 'Florida'), ('GA', 'Georgia'), ('HI', 'Hawaii'), ('ID', 'Idaho'),
    ('IL', 'Illinois'), ('IN', 'Indiana'), ('IA', 'Iowa'), ('KS', 'Kansas'),
    ('KY', 'Kentucky'), ('LA', 'Louisiana'), ('ME', 'Maine'), ('MD', 'Maryland'),
    ('MA', 'Massachusetts'), ('MI', 'Michigan'), ('MN', 'Minnesota'), ('MS', 'Mississippi'),
    ('MO', 'Missouri'), ('MT', 'Montana'), ('NE', 'Nebraska'), ('NV', 'Nevada'),
    ('NH', 'New Hampshire'), ('NJ', 'New Jersey'), ('NM', 'New Mexico'), ('NY', 'New York'),
    ('NC', 'North Carolina'), ('ND', 'North Dakota'), ('OH', 'Ohio'), ('OK', 'Oklahoma'),
    ('OR', 'Oregon'), ('PA', 'Pennsylvania'), ('RI', 'Rhode Island'), ('SC', 'South Carolina'),
    ('SD', 'South Dakota'), ('TN', 'Tennessee'), ('TX', 'Texas'), ('UT', 'Utah'),
    ('VT', 'Vermont'), ('VA', 'Virginia'), ('WA', 'Washington'), ('WV', 'West Virginia'),
    ('WI', 'Wisconsin'), ('WY', 'Wyoming')]

class AddressForm(Form):
    address_street_1 = StringField('Street 1', validators=[DataRequired()])
    address_street_2 = StringField('Street 2')
    address_city = StringField('City', validators=[DataRequired()])
    # address_state = StringField('State', validators=[DataRequired(), Length(min=2, max=2, message='Please use the two letter state code')])
    address_state = SelectField('State', choices=US_STATES, validators=[DataRequired()])
    address_postal_code = StringField('Zip/postal code', validators=[DataRequired(), Length(min=5, max=5, message='must be five digits')])
    address_country = StringField('Country', default='US', validators=[Disabled()])

class OnboardingForm(FlaskForm):
    name_first = StringField('First Name', validators=[DataRequired()])
    name_last = StringField('Last Name', validators=[DataRequired()])
    dob = DateField('Date of Birth', validators=[DataRequired()])
    ssn = StringField('Social Security Number', validators=[DataRequired(), Length(min=9, max=9, message='must be 9 digits no dashes')])
    email = StringField('Email Address', validators=[DataRequired()])
    phone_number = StringField('Phone Number', validators=[DataRequired()])
    full_address = FormField(AddressForm, label='')
    submit = SubmitField('Submit', render_kw={'class': 'btn btn-primary d-block mx-auto'})