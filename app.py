from flask import Flask, request, render_template, redirect, url_for

# Para iniciar nossa aplicação iremos chmar o framework flask 

app = Flask(__name__)

lista_produtos = [
    {"id":1, "Nome":"Pão", "Tipo":"Padaria","Preco":13.99},
    {"id":2, "Nome":"Leite", "Tipo":"Laticinos","Preco":6.00},
    {"id":3, "Nome":"Presunto", "Tipo":"Frios","Preco":60.00}

]

id_produto = 3

@app.route("/")
def pagina():
    return render_template("index.html", produtos=lista_produtos)

@app.post("/adicionar")
def adicionar():
    global id_produto
    n =  request.form['nome']
    t = request.form['tipo']
    p = request.form['preco']
    id_produto = id_produto + 1

    novo_produto = {"id":id_produto, "Nome":n, "Tipo":t, "Preco":p}

    # Adicionar o novo produto alista de produtos
    lista_produtos.append(novo_produto)
    # Apoós adicionar novo produtoa a lista iremos redirecionar para a pasta index, que irá exibir o novo produto na tabela de produtos
    return redirect(url_for("pagina"))

@app.get("/editar/<int:id>")
def editar(id):
    prod = None
    for p in lista_produtos:
        if p['id']==id:
            prod = p
            break

    return render_template("editar.html",produto = prod)


@app.post("/atualizar/<int:id>")
def atualizar(id):
    i = id
    n =  request.form['nome']
    t = request.form['tipo']
    pr = float(request.form['preco'])

    prod = None
    for p in lista_produtos:
        if(p['id']==id):
            prod = p
            break
    

    prod["Nome"] = n
    prod["Tipo"] = t
    prod["Preco"] = pr



    return redirect (url_for("pagina"))

@app.get("/apagar/<int:id>")
def apagar(id):

    global lista_produtos
    lista_produtos = [prod for prod in lista_produtos if prod['id'] != id]
    return redirect (url_for("pagina"))


app.run(debug=True)