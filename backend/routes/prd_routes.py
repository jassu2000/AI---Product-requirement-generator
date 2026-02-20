from flask import Blueprint, request, jsonify
from models import Product, PRD
from extensions import db
from services.ai_service import generate_prd_from_ai

prd_routes = Blueprint("prd_routes", __name__)

@prd_routes.route("/generate", methods=["POST"])
def generate_prd():
    data = request.get_json()

    product_name = data.get("product_name")
    idea = data.get("idea")

    if not product_name or not idea:
        return jsonify({"error": "Missing fields"}), 400

    product = Product.query.filter_by(name=product_name).first()

    if not product:
        product = Product(name=product_name)
        db.session.add(product)
        db.session.commit()

    latest_prd = PRD.query.filter_by(product_id=product.id).order_by(PRD.version.desc()).first()
    new_version = 1 if not latest_prd else latest_prd.version + 1

    ai_output = generate_prd_from_ai(idea)

    prd = PRD(
        product_id=product.id,
        version=new_version,
        idea_input=idea,
        problem_statement=ai_output["problem_statement"],
        target_user=ai_output["target_user"],
        features=ai_output["features"],
        metrics=ai_output["metrics"]
    )

    db.session.add(prd)
    db.session.commit()

    return jsonify({
        "version": prd.version,
        "problem_statement": prd.problem_statement,
        "target_user": prd.target_user,
        "features": prd.features,
        "metrics": prd.metrics
    })
