from flask import Flask, render_template, request, redirect, url_for
from models.model import db, Cliente, Endereco

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clientes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# === ROTAS CLIENTE ===

@app.route('/')
def index():
    clientes = Cliente.query.all()
    return render_template('index.html', clientes=clientes)

@app.route('/cliente/novo', methods=['GET', 'POST'])
def novo_cliente():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        cliente = Cliente(nome=nome, email=email)
        db.session.add(cliente)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('cliente.html')

@app.route('/cliente/editar/<int:id>', methods=['GET', 'POST'])
def editar_cliente(id):
    cliente = db.session.get(Cliente, id)
    if request.method == 'POST':
        cliente.nome = request.form['nome']
        cliente.email = request.form['email']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('cliente.html', cliente=cliente)

@app.route('/cliente/excluir/<int:id>')
def excluir_cliente(id):
    cliente = db.session.get(Cliente, id)
    db.session.delete(cliente)
    db.session.commit()
    return redirect(url_for('index'))

# === ROTAS ENDEREÇO ===

@app.route('/endereco/novo/<int:cliente_id>', methods=['GET', 'POST'])
def novo_endereco(cliente_id):
    if request.method == 'POST':
        rua = request.form['rua']
        cidade = request.form['cidade']
        endereco = Endereco(rua=rua, cidade=cidade, cliente_id=cliente_id)
        db.session.add(endereco)
        db.session.commit()
        return redirect(url_for('ver_enderecos', cliente_id=cliente_id))
    return render_template('endereco.html', cliente_id=cliente_id)

@app.route('/enderecos/<int:cliente_id>')
def ver_enderecos(cliente_id):
    cliente = db.session.get(Cliente, cliente_id)
    return render_template('listar.html', cliente=cliente)

# === CONSULTA COM JOIN ===

@app.route('/consulta')
def consulta_join():
    resultado = db.session.query(
        Cliente.nome,
        Endereco.rua,
        Endereco.cidade
    ).join(Endereco).all()

    return render_template('listar.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
