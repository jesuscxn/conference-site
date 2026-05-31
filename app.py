
from flask import Flask, render_template, request
from data import events, conference_info
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', events=events, info=conference_info)

@app.route('/search')
def search():
    query = request.args.get('q', '').lower()
    if not query:
        return render_template('partials/event_list.html', events=events)
    
    filtered_events = []
    for event in events:
        # Search in title, category, description
        if (query in event['title'].lower() or 
            query in event['category'].lower() or 
            query in event['description'].lower()):
            filtered_events.append(event)
            continue
        
        # Search in speakers
        for speaker in event['speakers']:
            full_name = f"{speaker['first_name']} {speaker['last_name']}".lower()
            if query in full_name:
                filtered_events.append(event)
                break
    
    return render_template('partials/event_list.html', events=filtered_events)

# Setup for local development
if __name__ == '__main__':
    app.run(debug=True, port=5000)
