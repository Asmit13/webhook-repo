import os
import hmac
import hashlib
from datetime import datetime
from flask import Blueprint, request, jsonify
from pymongo import MongoClient
from dotenv import load_dotenv
import certifi

load_dotenv()

webhook = Blueprint('Webhook', __name__, url_prefix='/webhook')

mongo_uri = os.getenv("MONGO_URI")
print("Mongo_URI:", mongo_uri)
client = MongoClient(
    mongo_uri,
    tls=True,
    tlsCAFile=certifi.where()
)

db = client["github_webhooks"]
collection = db["events"]

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")
print("Webhook Secret Loaded:", WEBHOOK_SECRET)  



def verify_signature(payload, signature_header):
    if not signature_header:
        return False

    sha_name, signature = signature_header.split('=')
    if sha_name != 'sha256':
        return False

    mac = hmac.new(
        WEBHOOK_SECRET.encode(),
        msg=payload,
        digestmod=hashlib.sha256
    )

    return hmac.compare_digest(mac.hexdigest(), signature)



@webhook.route('/receiver', methods=["POST"])
def receiver():
   
    print("Received a webhook request", request)  
    signature = request.headers.get("X-Hub-Signature-256")
    print("Received Signature:", signature)  
    event_type = request.headers.get("X-GitHub-Event")
    print("Received Event Type:", event_type)  
    payload = request.data
    print("Received Payload:", payload)  

    # if not verify_signature(payload, signature):
    #    return {"error": "Invalid signature"}, 403

    data = request.json
    print("Parsed JSON Data:", data)  


    if event_type == "push":

        author = data["pusher"]["name"]
        to_branch = data["ref"].split("/")[-1]
        timestamp = data["head_commit"]["timestamp"]
        commit_hash = data.get("head_commit", {}).get("id")

        document = {
            "request_id": commit_hash,
            "action_type": "push",
            "author": author,
            "from_branch": None,
            "to_branch": to_branch,
            "timestamp": datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            )
        }

        collection.insert_one(document)

    elif event_type == "pull_request":

        action = data["action"]
        pr = data["pull_request"]

  
        pr_number = data["number"] 
        request_id = data["pull_request"]["merge_commit_sha"] \
            if data["action"] == "closed" and data["pull_request"]["merged"] \
            else data["pull_request"]["head"]["sha"]
        
        if action == "opened":
            document = {
                "action_type": "pull_request",
                "author": pr["user"]["login"],
                "request_id": request_id,
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "timestamp": datetime.fromisoformat(
                    pr["created_at"].replace("Z", "+00:00")
                )
            }

            collection.insert_one(document)

        elif action == "closed" and pr["merged"]:
            document = {
                "action_type": "merge",
                "author": pr["merged_by"]["login"],
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "request_id": request_id,
                "timestamp": datetime.fromisoformat(
                    pr["merged_at"].replace("Z", "+00:00")
                )
            }

            collection.insert_one(document)

    return {}, 200

@webhook.route('/events', methods=["GET"])
def get_events():

    events = list(
        collection.find({}, {"_id": 0})
        .sort("timestamp", -1)
        .limit(20)
    )

    return jsonify(events), 200