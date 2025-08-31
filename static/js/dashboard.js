// Chart.js configurations and dashboard functionality
document.addEventListener('DOMContentLoaded', function() {
    // Retrieve data from session storage
    const stats = JSON.parse(sessionStorage.getItem('analysisStats'));
    const insights = sessionStorage.getItem('aiInsights');

    // Setup charts
    setupEngagementChart(stats);
    setupTimeHeatmap(stats);
    
    // Display insights
    displayInsights(insights);
});

function setupEngagementChart(stats) {
    const ctx = document.getElementById('engagementChart').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: stats.hourly_stats.map(stat => `${stat.day_of_week} ${stat.hour}:00`),
            datasets: [{
                label: 'Average Engagement',
                data: stats.hourly_stats.map(stat => stat.total_engagement),
                borderColor: '#0077b5',
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            plugins: {
                title: {
                    display: true,
                    text: 'Engagement Over Time'
                }
            }
        }
    });
}

function setupTimeHeatmap(stats) {
    const days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
    const hours = Array.from({length: 24}, (_, i) => i);
    
    const data = days.map(day => ({
        name: day,
        data: hours.map(hour => {
            const stat = stats.hourly_stats.find(s => s.day_of_week === day && s.hour === hour);
            return stat ? stat.total_engagement : 0;
        })
    }));

    const options = {
        series: data,
        chart: {
            type: 'heatmap',
            height: 350
        },
        dataLabels: {
            enabled: false
        },
        colors: ['#0077b5'],
        title: {
            text: 'Best Posting Times Heatmap'
        },
        xaxis: {
            categories: hours.map(h => `${h}:00`)
        }
    };

    const chart = new ApexCharts(document.getElementById('timeHeatmap'), options);
    chart.render();
}

function displayInsights(insights) {
    const insightsContainer = document.getElementById('aiInsights');
    insightsContainer.innerHTML = `
        <div class="insight-card">
            <h3>AI-Generated Insights</h3>
            <div class="insight-content">${insights}</div>
        </div>
    `;
}
