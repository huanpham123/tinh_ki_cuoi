from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('kinhdoanh.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        total_debt = float(request.form['total_debt'])
        monthly_payment = float(request.form['monthly_payment'])
        months_paid = float(request.form['months_paid'])

        remaining_debt = total_debt - (monthly_payment * months_paid)

        formatted_remaining_debt = "{:,.0f}".format(remaining_debt).replace(",", ".")

        if remaining_debt < 0:
            formatted_overpaid = "{:,.0f}".format(abs(remaining_debt)).replace(",", ".")
            result = f"Bạn đã trả đủ nợ và còn thừa {formatted_overpaid} đồng!"
            status = 'success'
        else:
            result = f"Số tiền cần trả ở kì cuối là: {formatted_remaining_debt} đồng."
            status = 'normal'

        return jsonify({'result': result, 'status': status})
    except (ValueError, KeyError):
        return jsonify({'error': 'Dữ liệu nhập không hợp lệ. Vui lòng kiểm tra lại.', 'status': 'error'}), 400

if __name__ == '__main__':
    app.run(debug=True)