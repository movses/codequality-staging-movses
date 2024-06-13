from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import text
from flask_restx import Api, Resource, fields

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

api = Api(app, version='1.0', title='Posts API',
          description='A simple Posts API with a SQL Injection vulnerability')

ns = api.namespace('posts', description='Posts operations')

post_model = api.model('Post', {
    'id': fields.Integer(readOnly=True, description='The post unique identifier'),
    'title': fields.String(required=True, description='The post title'),
    'content': fields.String(required=True, description='The post content')
})

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    content = db.Column(db.String(200))

def insert_example_posts():
    if Post.query.count() == 0:
        # Only insert if the table is empty to avoid duplicate entries on reload
        db.session.add(Post(id=1, title="First Post", content="This is the content of the first post."))
        db.session.add(Post(id=2, title="Second Post", content="This is the content of the second post."))
        db.session.add(Post(id=3, title="Third Post", content="This is the content of the third post."))
        db.session.commit()

@app.before_first_request
def create_tables_and_insert_initial_data():
    db.create_all()
    insert_example_posts()

@ns.route('/<int:id>')
@ns.response(404, 'Post not found')
@ns.param('id', 'The post identifier')
class PostResource(Resource):
    @ns.doc('get_post')
    @ns.marshal_with(post_model)
    def get(self, id):
        """Fetch a post given its identifier"""
        try:
            rawQueryString = f"SELECT * FROM post WHERE id = {id}"
            # ruleid: AIK_python_sqlalchemy_sql_injection
            query = text(rawQueryString)
            result = db.session.execute(query).fetchone()
            if result:
                return {'id': result.id, 'title': result.title, 'content': result.content}
            else:
                api.abort(404, "Post not found")
        except Exception as e:
            api.abort(400, f"Error occurred: {str(e)}")

@ns.route('/different_route/<int:id>')
@ns.response(404, 'Post not found')
@ns.param('id', 'The post identifier')
class PostResource(Resource):
    @ns.doc('get_post')
    @ns.marshal_with(post_model)
    def get(self, ida, digest):
        """Fetch a post given its identifier"""
        try:
            rawQueryString = f"SELECT * FROM post WHERE id = " + ida
            # ruleid: AIK_python_sqlalchemy_sql_injection
            query = text(rawQueryString)


            ab = "SELECT content FROM blobs WHERE digest = :digest;"
            # should not flag!
            # ok: AIK_python_sqlalchemy_sql_injection
            db.session.execute("CREATE DATABASE", {"digest": digest, "kowed": digest})
            db.session.execute(ab, {"digest": digest})

            result = db.session.execute(query).fetchone()
            a = f"SELECT * FROM users WHERE id =  " + ida
            # ruleid: AIK_python_sqlalchemy_sql_injection
            result = db.session.execute(a ,{"new": "asd"}) # safe usage, but still unsafely concatenated
            if result:
                return {'id': result.id, 'title': result.title, 'content': result.content}
            else:
                api.abort(404, "Post not found")
        except Exception as e:
            api.abort(400, f"Error occurred: {str(e)}")


@ns.route('/safe_posts/<int:id>')
@ns.response(404, 'Post not found')
@ns.param('id', 'The post identifier')
class SafePostResource(Resource):
    @ns.doc('get_safe_post')
    @ns.marshal_with(post_model)
    def get(self, id):
        """Fetch a post given its identifier using a parameterized query to avoid SQL injection"""
        try:
            query = "SELECT * FROM post WHERE id = :id"
            # ok: AIK_python_sqlalchemy_sql_injection
            result = db.session.execute(query, {'id': id})
            if result:
                return {'id': result.id, 'title': result.title, 'content': result.content}
            else:
                api.abort(404, "Post not found")
        except Exception as e:
            api.abort(400, f"Error occurred: {str(e)}")

api.add_namespace(ns)

if __name__ == '__main__':
    app.run(debug=True)
