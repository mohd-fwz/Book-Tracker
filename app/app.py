from flask import Flask,render_template,redirect,url_for,flash,request
from config import Config
from models import User,db,Book
from forms import RegisterForm,LoginForm,BookForm
from flask_login import LoginManager,login_user,logout_user,current_user,login_required

app = Flask(__name__)
app.config.from_object(Config)

login_manager = LoginManager(app)

db.init_app(app)
with app.app_context():
    db.create_all()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/")
def home():
    return render_template('base.html')

@app.route("/register",methods=['GET','POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        usrname = form.username.data
        email = form.email.data
        pwd = form.password.data
        existing_user = User.query.filter(
            (User.username == usrname) | (User.email == email)
        ).first()
        if existing_user:
            flash("Username or Email already exists","info")
            return redirect(url_for('register'))
        else:
            new_user = User(
                username = usrname,
                email = email,
            )
            new_user.set_password(pwd)
            db.session.add(new_user)
            db.session.commit()
            flash("Successfully added","Success")
            return redirect(url_for('Login'))
    return render_template('register.html',form = form)

@app.route("/login",methods = ['GET','POST'])
def Login():
    form = LoginForm()
    if form.validate_on_submit():
        usrname = form.username.data
        pwd = form.password.data
        user = User.query.filter(
            (User.username == usrname)
        ).first()
        if user and user.check_password(pwd):
            flash("Login successful","success")
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash("Username or password Incorrect","Failed")
            return redirect(url_for('Login'))
    return render_template('login.html',form = form)

@app.route('/logout', methods = ['GET'])
def logout():
    logout_user()
    flash("Logged out","info")
    return redirect(url_for('Login'))

@app.route('/dashboard',methods = ['GET','POST'])
@login_required
def dashboard():
    books = Book.query.filter(
        Book.user_id == current_user.id
    ).all()
    if request.method == 'POST':
        search = request.form.get('search')
        if search != '':
            books = Book.query.filter(
                Book.user_id == current_user.id,
                Book.title.ilike(f"%{search}%")
            ).all()
            if not books:
                books = Book.query.filter(
                    Book.user_id == current_user.id
                ).all()
                flash("Book not found","Failed")
    return render_template('dashboard.html',books = books)

@app.route("/add",methods = ['GET','POST'])
@login_required
def add():
    form = BookForm()
    if form.validate_on_submit():
        title = form.title.data
        author = form.author.data
        status = form.status.data
        new_book = Book(
            title = title,
            author = author,
            status = status,
            user_id = current_user.id
        )
        db.session.add(new_book)
        db.session.commit()
        flash("Book successfully added","Success")
        return redirect(url_for('dashboard'))
    return render_template('add.html',form = form)

@app.route("/update/<int:id>",methods = ['GET','POST'])
@login_required
def update(id):
    book = Book.query.filter(
        Book.user_id == current_user.id,
        Book.id == id
    ).first_or_404()
    form = BookForm()
    if form.validate_on_submit():
        book.title = form.title.data
        book.author = form.author.data
        book.status = form.status.data
        db.session.commit()
        flash("Book successfully updated","Success")
        return redirect(url_for('dashboard'))
    elif request.method == 'GET':
        form.title.data = book.title 
        form.author.data = book.author
        form.status.data = book.status
    return render_template('add.html',form = form)

@app.route("/delete/<int:id>")
@login_required
def delete(id):
    book = Book.query.filter(
        Book.user_id == current_user.id,
        Book.id == id
    ).first_or_404()
    db.session.delete(book)
    db.session.commit()
    flash('Deletion successful',"Success")
    return redirect(url_for('dashboard'))

@app.route("/toggle/<int:id>")
@login_required
def toggle_status(id):
    book = Book.query.filter(
        Book.user_id == current_user.id,
        Book.id == id
    ).first_or_404()
    if book.status == 'Read':
        book.status = 'Unread'
    else:
        book.status = 'Read'
    db.session.commit()
    flash('Updation successful','Success')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug = True)

