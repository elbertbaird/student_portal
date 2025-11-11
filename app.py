import os
from flask import Flask, render_template, redirect, url_for, request, flash
from models import db, Student
from forms import StudentForm
from flask_migrate import Migrate

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')  # change for prod
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'students.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate = Migrate(app, db)

    with app.app_context():
        db.create_all()

    @app.route('/')
    def index():
        students = Student.query.order_by(Student.last_name).all()
        q = request.args.get('q')
        if q:
            students = Student.query.filter(
                (Student.first_name.ilike(f"%{q}%")) | (Student.last_name.ilike(f"%{q}%"))
            ).all()
        return render_template('index.html', students=students)

    @app.route('/add', methods=['GET','POST'])
    def add_student():
        form = StudentForm()
        if form.validate_on_submit():
            s = Student(first_name=form.first_name.data,
                        last_name=form.last_name.data,
                        grade_level=form.grade_level.data,
                        gpa=form.gpa.data)
            db.session.add(s)
            db.session.commit()
            flash('Student added', 'success')
            return redirect(url_for('index'))
        return render_template('add_student.html', form=form)

    @app.route('/edit/<int:student_id>', methods=['GET','POST'])
    def edit_student(student_id):
        s = Student.query.get_or_404(student_id)
        form = StudentForm(obj=s)
        if form.validate_on_submit():
            form.populate_obj(s)
            db.session.commit()
            flash('Student updated', 'success')
            return redirect(url_for('index'))
        return render_template('edit_student.html', form=form, student=s)

    @app.route('/delete/<int:student_id>', methods=['POST'])
    def delete_student(student_id):
        s = Student.query.get_or_404(student_id)
        db.session.delete(s)
        db.session.commit()
        flash('Student deleted', 'warning')
        return redirect(url_for('index'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
