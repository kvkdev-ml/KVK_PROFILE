from flask import Flask, render_template,send_file,send_from_directory,Response
from flask_cors import CORS
import os
app = Flask(__name__)
CORS(app=app)
route_dict = {
    "/": "kvk.html",
    "/KVK": "portfolio.html",
    "/download_resume": "error.html",
    "/projects/ML": "ml.html",
    "/projects/genai":"genai.html"
}
@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def page(path):
    route = "/" + path
    if route in route_dict:
        return render_template(route_dict[route])
    return render_template("error.html"), 404
@app.route('/google69943db1115c0d22.html')
def google_verification():
    return send_from_directory(app.static_folder,'google69943db1115c0d22.html')
@app.route("/sitemap.xml")
def sitemap():

    pages = [
        "/",
        "/KVK",
        "/projects/ML",
        "/projects/genai"
    ]

    xml = """<?xml version="1.0" encoding="UTF-8"?>
    <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    """

    for page_url in pages:
        xml += f"""
        <url>
            <loc>https://kvk-profile-nu.vercel.app{page_url}</loc>
        </url>
        """

    xml += "</urlset>"

    return Response(xml, mimetype="application/xml")
@app.route("/robots.txt")
def robots():
    content = """User-agent: *
Allow: /

Sitemap: https://kvk-profile-nu.vercel.app/sitemap.xml
"""
    return Response(content, mimetype="text/plain")
@app.route('/download_resume')
def resume():
    return send_file(path_or_file=rf'{os.getcwd()}/static/K Vishal Kumar Resume.pdf',download_name='K Vishal Kumar.pdf')
if __name__=='__main__':
    app.run()
