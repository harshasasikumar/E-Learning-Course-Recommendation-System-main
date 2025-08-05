from flask import Flask, request, jsonify
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.stem.porter import PorterStemmer

nltk.download('punkt')
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

# Load data
data = pd.read_csv(r"C:\E-Learning-Course-Recommendation-System-main\Backend\Coursera.csv")
data = data[['Course Name', 'Difficulty Level', 'Course Description', 'Skills']]
data['Course Name'] = data['Course Name'].str.replace(' ', ',')
data['Course Name'] = data['Course Name'].str.replace(',,', ',')
data['Course Name'] = data['Course Name'].str.replace(':', '')
data['Course Description'] = data['Course Description'].str.replace(' ', ',')
data['Course Description'] = data['Course Description'].str.replace(',,', ',')
data['Course Description'] = data['Course Description'].str.replace('_', '')
data['Course Description'] = data['Course Description'].str.replace(':', '')
data['Course Description'] = data['Course Description'].str.replace('(', '')
data['Course Description'] = data['Course Description'].str.replace(')', '')
data['Skills'] = data['Skills'].str.replace('(', '')
data['Skills'] = data['Skills'].str.replace(')', '')

data['tags'] = data['Course Name'] + data['Difficulty Level'] + data['Course Description'] + data['Skills']

new_df = data[['Course Name', 'tags']]
new_df['tags'] = new_df['tags'].str.replace(',', ' ')
new_df['Course Name'] = new_df['Course Name'].str.replace(',', ' ')
new_df.rename(columns={'Course Name': 'course_name'}, inplace=True)
new_df['tags'] = new_df['tags'].apply(lambda x: x.lower())

# Apply stemming
ps = PorterStemmer()
def stem(text):
    y = []
    for i in text.split():
        y.append(ps.stem(i))
    return " ".join(y)

new_df['tags'] = new_df['tags'].apply(stem)

# Vectorization
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(new_df['tags']).toarray()
similarity = cosine_similarity(vectors)

@app.route('/')  # This is VERY important
def home():
    return 'E-Learning Course Recommendation API is Running!'

@app.route('/recommend', methods=['POST'])
def recommend():
    course = request.json['course']
    course_index = new_df[new_df['course_name'] == course].index[0]
    distances = similarity[course_index]
    course_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:7]

    recommendations = []
    for i in course_list:
        recommendations.append(new_df.iloc[i[0]].course_name)

    return jsonify({'recommended_courses': recommendations})

if __name__ == '__main__':
    app.run(debug=True)