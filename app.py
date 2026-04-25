from flask import Flask, render_template, request

app = Flask(__name__)

def analyze(mood, sleep, stress):
    if sleep < 5:
        return "Low sleep is affecting your mood."
    elif stress > 7:
        return "High stress detected. Consider relaxation."
    elif mood < 4:
        return "Low mood detected. Try improving sleep or reducing stress."
    else:
        return "Your mental health patterns look stable."

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        mood = int(request.form['mood'])
        sleep = float(request.form['sleep'])
        stress = int(request.form['stress'])
        result = analyze(mood, sleep, stress)

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)