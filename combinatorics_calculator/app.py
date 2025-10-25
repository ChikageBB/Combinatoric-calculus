from flask import Flask, render_template, request, flash, redirect, url_for

from combinatorics_utils import (
    arrangement_no_rep, arrangement_with_rep,
    permutation_no_rep, permutation_with_rep,
    combinations_no_rep, combinations_with_rep,
    hypergeom_all_marked, hypergeom_exact_r
)

app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/', methods=['POST'])
def compute():
    form = request.form
    try:
        # КОМБИНАТОРИКА
        if 'ctype' in form:
            n = int(form['n'])

            if n < 0:
                raise ValueError("n должно быть неотрицательным")

            k_raw = form.get('k')
            k = int(k_raw) if k_raw else None

            if k is not None and k < 0:
                raise ValueError("k должно быть неотрицательным")

            parts_raw = form.get('parts', '').strip()
            parts = []

            if parts_raw:
                try:
                    parts = [int(x.strip()) for x in parts_raw.split(',') if x.strip()]
                except ValueError:
                    raise ValueError("Все nᵢ должны быть целыми числами")

            ctype = form['ctype'] # тип вычисления

            if ctype == 'arrangement_no_rep':
                result = arrangement_no_rep(n, k)
            elif ctype == 'arrangement_rep':
                result = arrangement_with_rep(n, k)
            elif ctype == 'permutation_no_rep':
                result = permutation_no_rep(n)
            elif ctype == 'permutation_rep':
                if not parts:
                    raise ValueError("Введите n₁,n₂,…,nₖ через запятую")
                if any(p < 0 for p in parts):
                    raise ValueError("nᵢ не может быть отрицательным")
                result = permutation_with_rep(parts)
            elif ctype == 'combination_no_rep':
                result = combinations_no_rep(n, k)
            elif ctype == 'combination_rep':
                result = combinations_with_rep(n, k)
            else:
                raise ValueError("Неизвестный тип вычисления")

            return render_template('index.html', comb_result=result)

        # ВЕРОЯТНОСТИ
        elif 'pn' in form:
            n = int(form['pn'])
            m = int(form['pm'])
            k = int(form['pk'])

            if any(x < 0 for x in (n, m, k)):
                raise ValueError("Все значения должны быть неотрицательными")

            if m > n:
                raise ValueError("m не может быть больше n")
            if k > n:
                raise ValueError("k не может быть больше n")

            if form['ptype'] == 'all_marked':
                prob, exact = hypergeom_all_marked(n, m, k)
            else:
                r = int(form.get('pr', 0))

                if r < 0:
                    raise ValueError("r не может быть отрицательным")

                prob, exact = hypergeom_exact_r(n, m, k, r)
            return render_template('index.html', prob_result=True, prob_exact=exact, prob_approx=str(prob))


    except ValueError as e:
        flash(f"Ошибка: {e}", "danger")
    except Exception as e:
        flash(f"Внутренняя ошибка: {e}", "warning")

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)