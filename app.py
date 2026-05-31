from flask import Flask, make_response, redirect, render_template, request, url_for
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key'



def validate_phone(raw_phone: str):
    phone = raw_phone.strip()

    allowed_chars = set('0123456789 ()-+.')

    if any(ch not in allowed_chars for ch in phone):
        return None, 'Недопустимый ввод. В номере телефона встречаются недопустимые символы.'

    digits = ''.join(ch for ch in phone if ch.isdigit())

    if phone.startswith('+7') or phone.startswith('8'):
        required_length = 11
    else:
        required_length = 10

    if len(digits) != required_length:
        return None, 'Недопустимый ввод. Неверное количество цифр.'

    if required_length == 11:
        core = digits[1:]
    else:
        core = digits

    formatted = f'8-{core[0:3]}-{core[3:6]}-{core[6:8]}-{core[8:10]}'
    return formatted, None


@app.route('/')
def index():
    response = make_response(render_template('index.html'))
    if 'demo_cookie' not in request.cookies:
        response.set_cookie('demo_cookie', 'flask-demo')
    return response


@app.route('/url-params')
def url_params():
    params = list(request.args.items())
    return render_template('url_params.html', params=params)


@app.route('/headers')
def headers_page():
    headers = list(request.headers.items())
    return render_template('headers.html', headers=headers)


@app.route('/cookies')
def cookies_page():
    cookies = list(request.cookies.items())
    return render_template('cookies.html', cookies=cookies)


@app.route('/set-demo-cookie')
def set_demo_cookie():
    response = make_response(redirect(url_for('cookies_page')))
    response.set_cookie('demo_cookie', 'flask-demo')
    return response


@app.route('/auth', methods=['GET', 'POST'])
def auth():
    submitted_data = None
    if request.method == 'POST':
        submitted_data = list(request.form.items())
    return render_template('auth.html', submitted_data=submitted_data)


@app.route('/phone', methods=['GET', 'POST'])
def phone():
    phone_value = ''
    error_message = None
    formatted_phone = None

    if request.method == 'POST':
        phone_value = request.form.get('phone', '')
        formatted_phone, error_message = validate_phone(phone_value)

    return render_template(
        'phone.html',
        phone_value=phone_value,
        error_message=error_message,
        formatted_phone=formatted_phone,
    )


if __name__ == '__main__':
    app.run(debug=True)
