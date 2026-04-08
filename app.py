from flask import Flask, request, jsonify
from models import Platform

app = Flask(__name__)
platform = Platform()

# Pre-populate some test data
tutor1 = platform.register_tutor("Varshan", "varshan@example.com", ["Python", "Machine Learning"])
student1 = platform.register_student("Rahul", "rahul@example.com", ["Python"])

@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Peer Tutoring API. Ready for OOSE evaluation."})

@app.route('/catalog', methods=['GET'])
def get_catalog():
    return jsonify({"available_skills": platform.skill_catalog})

@app.route('/match', methods=['GET'])
def match_tutor():
    skill = request.args.get('skill')
    if not skill:
        return jsonify({"error": "Please provide a skill parameter"}), 400
    
    matches = platform.find_match(skill)
    return jsonify({"tutors": [t.to_dict() for t in matches]})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')