from flask import Blueprint, render_template, redirect, url_for, request, session, abort
from alloy.form import OnboardingForm
from datetime import date
from alloy.create_eval import headers, submit_eval, encoded_auth_string

bp = Blueprint("main", __name__)

@bp.route('/')
def home():
    # return render_template('home.html')
    return render_template('layout.html')

@bp.route('/onboarding', methods=['GET', 'POST'])
def onboarding():
    form = OnboardingForm()
    if request.method == 'POST' and form.validate_on_submit():
        payload = {
            'name_first': form.name_first.data,
            'name_last': form.name_last.data,
            'address_line_1': form.full_address.address_street_1.data,
            'address_line_2': form.full_address.address_street_2.data,
            'address_city': form.full_address.address_city.data,
            'address_state': form.full_address.address_state.data,
            'address_postal_code': form.full_address.address_postal_code.data,
            'address_country_code': form.full_address.address_country.data,
            'birth_date': form.dob.data.strftime('%Y-%m-%d'),
            'document_ssn': form.ssn.data,
            'email_address': form.email.data,
            'phone_number': form.phone_number.data
        }
        print(payload)
        # return redirect(url_for('main.onboarding'))
        outcome = submit_eval(headers, payload)
        session['decision'] = outcome
        return redirect(url_for('main.status'))
    return render_template('onboarding.html', form=form)

@bp.route('/status', methods=['GET'])
def status():
    outcome = session.get('decision', None)
    print(outcome)
    if outcome is None:
        return redirect(url_for('main.onboarding'))
    else:
        return render_template('status.html', decision=outcome)
