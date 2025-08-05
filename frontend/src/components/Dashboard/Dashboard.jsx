import React, { useState } from 'react';
import axios from 'axios';

function Dashboard() {
  const [course, setCourse] = useState('');
  const [recommendations, setRecommendations] = useState([]);

  const handleRecommend = () => {
    axios.post('http://localhost:5000/recommend', { course })
      .then(response => {
        setRecommendations(response.data.recommended_courses);
      })
      .catch(error => {
        console.error('Error fetching recommendations:', error);
      });
  };

  return (
    <div className="recommendation-container">
      <h1>Course Recommendation System</h1>
      <input
        type="text"
        value={course}
        onChange={(e) => setCourse(e.target.value)}
        placeholder="Enter Course Name"
      />
      <button onClick={handleRecommend}>Get Recommendations</button>

      {recommendations.length > 0 && (
        <div>
          <h2>Recommended Courses:</h2>
          <ul>
            {recommendations.map((rec, index) => (
              <li key={index}>{rec}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default Dashboard;