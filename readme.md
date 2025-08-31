






















\\landing page 

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LinkedIn Analytics Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }


        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #0a54df 0%, #f7f7f7 100%);
            min-height: 100vh;
            overflow-x: hidden;
        }


        .animated-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            background: linear-gradient(135deg, #119ef0 0%, #340761 100%);
        }


        .animated-bg::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.03'%3E%3Ccircle cx='30' cy='30' r='2'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E") repeat;
            animation: drift 20s ease-in-out infinite;
        }


        @keyframes drift {
            0%, 100% { transform: translateX(0px) translateY(0px); }
            25% { transform: translateX(10px) translateY(-10px); }
            50% { transform: translateX(-5px) translateY(10px); }
            75% { transform: translateX(-10px) translateY(-5px); }
        }


        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }


        .header {
            text-align: center;
            padding: 40px 0;
        }


        .header h1 {
            font-size: clamp(2.5rem, 5vw, 4rem);
            font-weight: 800;
            background: linear-gradient(135deg, #ffffff, #e3f2fd);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 20px;
            letter-spacing: -0.02em;
            animation: fadeInUp 1s ease-out;
        }


        .header .subtitle {
            font-size: 1.25rem;
            color: rgba(255, 255, 255, 0.9);
            font-weight: 300;
            animation: fadeInUp 1s ease-out 0.2s both;
        }


        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }


        .main-card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 24px;
            padding: 50px;
            margin: 40px auto;
            max-width: 700px;
            box-shadow:
                0 25px 50px -12px rgba(0, 0, 0, 0.25),
                0 0 0 1px rgba(255, 255, 255, 0.1);
            animation: fadeInUp 1s ease-out 0.4s both;
            position: relative;
            overflow: hidden;
        }


        .main-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #0077b5, #00a0dc, #0077b5);
            animation: shimmer 3s ease-in-out infinite;
        }


        @keyframes shimmer {
            0%, 100% { transform: translateX(-100%); }
            50% { transform: translateX(100%); }
        }


        .description {
            text-align: center;
            margin-bottom: 40px;
        }


        .description h2 {
            font-size: 1.75rem;
            color: #1a1a1a;
            margin-bottom: 16px;
            font-weight: 600;
        }


        .description p {
            font-size: 1.1rem;
            color: #666;
            line-height: 1.6;
            max-width: 500px;
            margin: 0 auto;
        }


        .upload-section {
            margin-bottom: 40px;
        }


        .file-upload-container {
            position: relative;
            margin-bottom: 30px;
        }


        .file-upload {
            border: 3px dashed #d1d5db;
            border-radius: 16px;
            padding: 40px 20px;
            text-align: center;
            transition: all 0.3s ease;
            cursor: pointer;
            background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
            position: relative;
            overflow: hidden;
        }


        .file-upload:hover {
            border-color: #0077b5;
            background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
            transform: translateY(-2px);
            box-shadow: 0 10px 25px -5px rgba(0, 119, 181, 0.2);
        }


        .file-upload.drag-over {
            border-color: #0077b5;
            background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%);
            transform: scale(1.02);
        }


        .upload-icon {
            width: 64px;
            height: 64px;
            margin: 0 auto 20px;
            background: linear-gradient(135deg, #0077b5, #00a0dc);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: all 0.3s ease;
        }


        .file-upload:hover .upload-icon {
            transform: scale(1.1) rotate(5deg);
        }


        .upload-text {
            font-size: 1.1rem;
            color: #374151;
            margin-bottom: 10px;
            font-weight: 500;
        }


        .upload-subtext {
            font-size: 0.95rem;
            color: #6b7280;
        }


        .file-input {
            position: absolute;
            opacity: 0;
            width: 100%;
            height: 100%;
            cursor: pointer;
        }


        .file-list {
            margin-top: 20px;
        }


        .file-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 12px 16px;
            background: #f8fafc;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            margin-bottom: 8px;
            animation: slideInUp 0.3s ease-out;
        }


        @keyframes slideInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }


        .file-name {
            font-weight: 500;
            color: #374151;
        }


        .file-size {
            font-size: 0.875rem;
            color: #6b7280;
        }


        .remove-file {
            background: none;
            border: none;
            color: #ef4444;
            cursor: pointer;
            padding: 4px;
            border-radius: 4px;
            transition: all 0.2s ease;
        }


        .remove-file:hover {
            background: #fef2f2;
            transform: scale(1.1);
        }


        .analyze-button {
            width: 100%;
            background: linear-gradient(135deg, #0077b5 0%, #00a0dc 100%);
            color: white;
            border: none;
            padding: 18px 32px;
            border-radius: 12px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }


        .analyze-button:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none !important;
        }


        .analyze-button:not(:disabled):hover {
            transform: translateY(-2px);
            box-shadow: 0 15px 35px -5px rgba(0, 119, 181, 0.4);
        }


        .analyze-button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
            transition: left 0.6s ease;
        }


        .analyze-button:hover::before {
            left: 100%;
        }


        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 60px;
            padding: 0 20px;
        }


        .feature-card {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 30px;
            text-align: center;
            transition: all 0.3s ease;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }


        .feature-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.15);
        }


        .feature-icon {
            width: 48px;
            height: 48px;
            margin: 0 auto 16px;
            background: linear-gradient(135deg, #0077b5, #00a0dc);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
        }


        .feature-title {
            font-size: 1.1rem;
            font-weight: 600;
            color: #1a1a1a;
            margin-bottom: 8px;
        }


        .feature-description {
            font-size: 0.95rem;
            color: #666;
            line-height: 1.5;
        }


        .loading-spinner {
            display: none;
            width: 24px;
            height: 24px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-top: 3px solid white;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin-right: 10px;
        }


        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }


        .button-text {
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }


        @media (max-width: 768px) {
            .main-card {
                padding: 30px 25px;
                margin: 20px;
                border-radius: 20px;
            }
           
            .header h1 {
                font-size: 2.5rem;
            }
           
            .features {
                grid-template-columns: 1fr;
                margin-top: 40px;
            }
        }
    </style>
</head>
<body>
    <div class="animated-bg"></div>
   
    <div class="container">
        <header class="header">
            <h1>LinkedIn Analytics Dashboard</h1>
            <p class="subtitle">Transform your LinkedIn data into actionable insights</p>
        </header>


        <div class="main-card">
            <div class="description">
                <h2>Discover Your Best Posting Times</h2>
                <p>Upload your LinkedIn data export to get personalized insights into your post performance, engagement patterns, and optimal posting schedules powered by AI analysis.</p>
            </div>


            <div class="upload-section">
                <div class="file-upload-container">
                    <div class="file-upload" id="fileUpload">
                        <div class="upload-icon">
                            <svg width="28" height="28" fill="white" viewBox="0 0 24 24">
                                <path d="M14,2H6A2,2 0 0,0 4,4V20A2,2 0 0,0 6,22H18A2,2 0 0,0 20,20V8L14,2M18,20H6V4H13V9H18V20Z"/>
                            </svg>
                        </div>
                        <div class="upload-text">Drop your LinkedIn data files here</div>
                        <div class="upload-subtext">or click to browse • Supports Posts.csv, Shares.csv</div>
                        <input type="file" class="file-input" id="fileInput" multiple accept=".csv" />
                    </div>
                </div>


                <div class="file-list" id="fileList"></div>


                <button class="analyze-button" id="analyzeButton" disabled>
                    <span class="button-text">
                        <div class="loading-spinner"></div>
                        <span class="button-label">Select Files to Continue</span>
                    </span>
                </button>
            </div>
        </div>


        <div class="features">
            <div class="feature-card">
                <div class="feature-icon">
                    <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                        <path d="M3,3V21L12,18L21,21V3H3M5,5H19V17.16L12,14.84L5,17.16V5Z"/>
                    </svg>
                </div>
                <div class="feature-title">Smart Timing Analysis</div>
                <div class="feature-description">Discover when your audience is most active and engaged with your content</div>
            </div>


            <div class="feature-card">
                <div class="feature-icon">
                    <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                        <path d="M16,6L18.29,8.29L13.41,13.17L9.41,9.17L2,16.59L3.41,18L9.41,12L13.41,16L19.71,9.71L22,12V6H16Z"/>
                    </svg>
                </div>
                <div class="feature-title">Engagement Insights</div>
                <div class="feature-description">Track likes, comments, and shares across all your posts with visual trends</div>
            </div>


            <div class="feature-card">
                <div class="feature-icon">
                    <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                        <path d="M17,8C8,10 5.9,16.17 3.82,21.34L5.71,22L6.66,19.7C7.14,19.87 7.64,20 8,20C19,20 22,3 22,3C21,5 14,5.25 9,6.25C4,7.25 2,11.5 2,13.5C2,15.5 3.75,17.25 3.75,17.25C7,8 17,8 17,8Z"/>
                    </svg>
                </div>
                <div class="feature-title">AI-Powered Recommendations</div>
                <div class="feature-description">Get personalized posting strategies based on your unique engagement patterns</div>
            </div>
        </div>
    </div>


    <script>
        // File upload functionality
        const fileUpload = document.getElementById('fileUpload');
        const fileInput = document.getElementById('fileInput');
        const fileList = document.getElementById('fileList');
        const analyzeButton = document.getElementById('analyzeButton');
        const buttonLabel = document.querySelector('.button-label');
        const loadingSpinner = document.querySelector('.loading-spinner');


        let selectedFiles = [];


        // Drag and drop handlers
        fileUpload.addEventListener('dragover', (e) => {
            e.preventDefault();
            fileUpload.classList.add('drag-over');
        });


        fileUpload.addEventListener('dragleave', (e) => {
            e.preventDefault();
            if (!fileUpload.contains(e.relatedTarget)) {
                fileUpload.classList.remove('drag-over');
            }
        });


        fileUpload.addEventListener('drop', (e) => {
            e.preventDefault();
            fileUpload.classList.remove('drag-over');
            const files = Array.from(e.dataTransfer.files).filter(file => file.name.endsWith('.csv'));
            handleFiles(files);
        });


        fileUpload.addEventListener('click', () => {
            fileInput.click();
        });


        fileInput.addEventListener('change', (e) => {
            const files = Array.from(e.target.files);
            handleFiles(files);
        });


        function handleFiles(files) {
            files.forEach(file => {
                if (!selectedFiles.find(f => f.name === file.name)) {
                    selectedFiles.push(file);
                }
            });
            updateFileList();
            updateAnalyzeButton();
        }


        function updateFileList() {
            fileList.innerHTML = '';
            selectedFiles.forEach((file, index) => {
                const fileItem = document.createElement('div');
                fileItem.className = 'file-item';
                fileItem.innerHTML = `
                    <div>
                        <div class="file-name">${file.name}</div>
                        <div class="file-size">${formatFileSize(file.size)}</div>
                    </div>
                    <button class="remove-file" onclick="removeFile(${index})">
                        <svg width="16" height="16" fill="currentColor" viewBox="0 0 24 24">
                            <path d="M19,6.41L17.59,5L12,10.59L6.41,5L5,6.41L10.59,12L5,17.59L6.41,19L12,13.41L17.59,19L19,17.59L13.41,12L19,6.41Z"/>
                        </svg>
                    </button>
                `;
                fileList.appendChild(fileItem);
            });
        }


        function removeFile(index) {
            selectedFiles.splice(index, 1);
            updateFileList();
            updateAnalyzeButton();
        }


        function updateAnalyzeButton() {
            if (selectedFiles.length > 0) {
                analyzeButton.disabled = false;
                buttonLabel.textContent = `Analyze ${selectedFiles.length} File${selectedFiles.length > 1 ? 's' : ''}`;
            } else {
                analyzeButton.disabled = true;
                buttonLabel.textContent = 'Select Files to Continue';
            }
        }


        function formatFileSize(bytes) {
            if (bytes === 0) return '0 Bytes';
            const k = 1024;
            const sizes = ['Bytes', 'KB', 'MB', 'GB'];
            const i = Math.floor(Math.log(bytes) / Math.log(k));
            return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
        }


        // Analyze button functionality
        analyzeButton.addEventListener('click', () => {
            if (selectedFiles.length === 0) return;
           
            // Show loading state
            loadingSpinner.style.display = 'inline-block';
            buttonLabel.textContent = 'Analyzing Data...';
            analyzeButton.disabled = true;
           
            // Simulate processing time
            setTimeout(() => {
                // In a real app, you would process the files here
                // and then redirect to the results page
                alert('Analysis complete! In a real app, you would now be redirected to the results page.');
               
                // Reset button state
                loadingSpinner.style.display = 'none';
                buttonLabel.textContent = `Analyze ${selectedFiles.length} File${selectedFiles.length > 1 ? 's' : ''}`;
                analyzeButton.disabled = false;
            }, 2000);
        });


        // Add some interactive animations
        document.querySelectorAll('.feature-card').forEach((card, index) => {
            card.style.animationDelay = `${0.6 + index * 0.1}s`;
            card.classList.add('fadeInUp');
        });


        // Add CSS animation class
        const style = document.createElement('style');
        style.textContent = `
            .fadeInUp {
                animation: fadeInUp 0.8s ease-out both;
            }
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>



//result page

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Analytics Dashboard - LinkedIn Analytics</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
            min-height: 100vh;
            color: #1a202c;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px;
        }

        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding: 20px 0;
            border-bottom: 1px solid rgba(0, 0, 0, 0.1);
        }

        .header h1 {
            font-size: 2rem;
            font-weight: 700;
            color: #1a202c;
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .logo-icon {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, #0077b5, #00a0dc);
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .refresh-btn {
            background: linear-gradient(135deg, #f1f5f9, #e2e8f0);
            border: 1px solid #cbd5e1;
            padding: 12px 20px;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            gap: 8px;
            font-weight: 500;
            color: #475569;
        }

        .refresh-btn:hover {
            background: linear-gradient(135deg, #e2e8f0, #cbd5e1);
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 24px;
            margin-bottom: 40px;
        }

        .stat-card {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 28px;
            border: 1px solid rgba(255, 255, 255, 0.3);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }

        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: var(--card-accent, linear-gradient(90deg, #0077b5, #00a0dc));
        }

        .stat-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.12);
        }

        .stat-card.total-posts {
            --card-accent: linear-gradient(90deg, #0077b5, #00a0dc);
        }

        .stat-card.avg-engagement {
            --card-accent: linear-gradient(90deg, #10b981, #059669);
        }

        .stat-card.top-post {
            --card-accent: linear-gradient(90deg, #f59e0b, #d97706);
        }

        .stat-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 20px;
        }

        .stat-title {
            font-size: 0.875rem;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .stat-icon {
            width: 44px;
            height: 44px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #f1f5f9, #e2e8f0);
            border: 1px solid #e2e8f0;
        }

        .stat-value {
            font-size: 2.5rem;
            font-weight: 800;
            color: #1a202c;
            margin-bottom: 8px;
            line-height: 1;
        }

        .stat-label {
            font-size: 0.95rem;
            color: #64748b;
            margin-bottom: 16px;
        }

        .stat-change {
            display: flex;
            align-items: center;
            gap: 4px;
            font-size: 0.875rem;
            font-weight: 500;
        }

        .stat-change.positive {
            color: #059669;
        }

        .stat-change.neutral {
            color: #64748b;
        }

        .top-post-content {
            background: #f8fafc;
            border-radius: 12px;
            padding: 16px;
            margin-top: 16px;
            border-left: 4px solid #f59e0b;
        }

        .top-post-title {
            font-weight: 600;
            color: #1a202c;
            margin-bottom: 8px;
            font-size: 1rem;
            line-height: 1.4;
        }

        .top-post-stats {
            display: flex;
            gap: 16px;
            font-size: 0.875rem;
            color: #64748b;
        }

        .top-post-stat {
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .pulse {
            animation: pulse 2s ease-in-out infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }

        .fade-in {
            animation: fadeIn 0.8s ease-out forwards;
            opacity: 0;
        }

        .fade-in:nth-child(1) { animation-delay: 0.1s; }
        .fade-in:nth-child(2) { animation-delay: 0.2s; }
        .fade-in:nth-child(3) { animation-delay: 0.3s; }

        .best-time-section {
            margin: 50px 0;
        }

        .timing-cards {
            display: grid;
            grid-template-columns: 1fr 1fr 1fr;
            gap: 24px;
            margin-top: 24px;
        }

        .timing-card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 24px;
            border: 1px solid rgba(255, 255, 255, 0.3);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }

        .timing-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.12);
        }

        .timing-card.primary::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, #10b981, #059669);
        }

        .timing-card.secondary::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, #3b82f6, #1d4ed8);
        }

        .timing-card.insights::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, #8b5cf6, #7c3aed);
        }

        .timing-header {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 20px;
        }

        .timing-icon {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .primary-icon {
            background: linear-gradient(135deg, #10b981, #059669);
        }

        .secondary-icon {
            background: linear-gradient(135deg, #3b82f6, #1d4ed8);
        }

        .insights-icon {
            background: linear-gradient(135deg, #8b5cf6, #7c3aed);
        }

        .timing-title {
            font-size: 1.1rem;
            font-weight: 600;
            color: #1a202c;
        }

        .time-display {
            text-align: center;
            margin-bottom: 20px;
        }

        .day {
            display: block;
            font-size: 1.1rem;
            font-weight: 500;
            color: #64748b;
            margin-bottom: 4px;
        }

        .time {
            display: block;
            font-size: 2.25rem;
            font-weight: 800;
            color: #10b981;
            line-height: 1;
        }

        .confidence {
            margin-bottom: 16px;
        }

        .confidence-bar {
            width: 100%;
            height: 6px;
            background: #e2e8f0;
            border-radius: 3px;
            overflow: hidden;
            margin-bottom: 8px;
        }

        .confidence-fill {
            height: 100%;
            background: linear-gradient(90deg, #10b981, #059669);
            border-radius: 3px;
            transition: width 1.5s ease-out;
        }

        .confidence-text {
            font-size: 0.875rem;
            color: #64748b;
            font-weight: 500;
        }

        .expected-engagement {
            font-size: 0.95rem;
            color: #374151;
            text-align: center;
            padding: 12px;
            background: #f0fdf4;
            border-radius: 8px;
            border-left: 4px solid #10b981;
        }

        .alt-time-list {
            space-y: 12px;
        }

        .alt-time-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px 16px;
            background: #f8fafc;
            border-radius: 8px;
            margin-bottom: 8px;
            border-left: 3px solid #3b82f6;
            transition: all 0.2s ease;
        }

        .alt-time-item:hover {
            background: #f1f5f9;
            transform: translateX(2px);
        }

        .alt-time {
            display: flex;
            flex-direction: column;
        }

        .alt-day {
            font-weight: 600;
            color: #374151;
            font-size: 0.95rem;
        }

        .alt-hour {
            font-size: 0.875rem;
            color: #64748b;
        }

        .alt-engagement {
            font-weight: 500;
            color: #3b82f6;
            font-size: 0.875rem;
        }

        .insight-text {
            line-height: 1.6;
            color: #374151;
            margin-bottom: 16px;
            font-size: 0.95rem;
        }

        .next-suggestion {
            background: linear-gradient(135deg, #fef3c7, #fde68a);
            border-radius: 8px;
            padding: 16px;
            border-left: 4px solid #f59e0b;
        }

        .suggestion-label {
            font-size: 0.875rem;
            color: #92400e;
            font-weight: 500;
            margin-bottom: 4px;
        }

        .suggestion-time {
            font-size: 1.1rem;
            font-weight: 700;
            color: #92400e;
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .charts-section {
            margin-top: 40px;
        }

        .section-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #1a202c;
            margin-bottom: 24px;
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .coming-soon {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 40px;
            text-align: center;
            border: 2px dashed #cbd5e1;
            color: #64748b;
        }

        @media (max-width: 768px) {
            .container {
                padding: 15px;
            }
            
            .header {
                flex-direction: column;
                gap: 16px;
                text-align: center;
            }
            
            .header h1 {
                font-size: 1.75rem;
            }
            
            .stats-grid {
                grid-template-columns: 1fr;
                gap: 20px;
            }
            
            .stat-card {
                padding: 24px;
            }
            
            .stat-value {
                font-size: 2rem;
            }

            .timing-cards {
                grid-template-columns: 1fr;
                gap: 20px;
            }

            .timing-card {
                padding: 20px;
            }

            .time-display .time {
                font-size: 1.75rem;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1>
                <div class="logo-icon">
                    <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                        <path d="M16,6L18.29,8.29L13.41,13.17L9.41,9.17L2,16.59L3.41,18L9.41,12L13.41,16L19.71,9.71L22,12V6H16Z"/>
                    </svg>
                </div>
                Analytics Dashboard
            </h1>
            <button class="refresh-btn" onclick="refreshData()">
                <svg width="18" height="18" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M17.65,6.35C16.2,4.9 14.21,4 12,4A8,8 0 0,0 4,12A8,8 0 0,0 12,20C15.73,20 18.84,17.45 19.73,14H17.65C16.83,16.33 14.61,18 12,18A6,6 0 0,1 6,12A6,6 0 0,1 12,6C13.66,6 15.14,6.69 16.22,7.78L13,11H20V4L17.65,6.35Z"/>
                </svg>
                Refresh Data
            </button>
        </header>

        <div class="stats-grid">
            <!-- Total Posts Card -->
            <div class="stat-card total-posts fade-in">
                <div class="stat-header">
                    <div class="stat-title">
                        <svg width="16" height="16" fill="#64748b" viewBox="0 0 24 24">
                            <path d="M19,3H5C3.89,3 3,3.89 3,5V19A2,2 0 0,0 5,21H19A2,2 0 0,0 21,19V5C21,3.89 20.1,3 19,3M19,5V19H5V5H19Z"/>
                        </svg>
                        Total Posts
                    </div>
                    <div class="stat-icon">
                        <svg width="20" height="20" fill="#0077b5" viewBox="0 0 24 24">
                            <path d="M14,2H6A2,2 0 0,0 4,4V20A2,2 0 0,0 6,22H18A2,2 0 0,0 20,20V8L14,2M18,20H6V4H13V9H18V20Z"/>
                        </svg>
                    </div>
                </div>
                <div class="stat-value pulse" id="totalPosts">247</div>
                <div class="stat-label">Posts analyzed from your profile</div>
                <div class="stat-change positive">
                    <svg width="16" height="16" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M13,20H11V8L5.5,13.5L4.08,12.08L12,4.16L19.92,12.08L18.5,13.5L13,8V20Z"/>
                    </svg>
                    +12 this month
                </div>
            </div>

            <!-- Average Engagement Card -->
            <div class="stat-card avg-engagement fade-in">
                <div class="stat-header">
                    <div class="stat-title">
                        <svg width="16" height="16" fill="#64748b" viewBox="0 0 24 24">
                            <path d="M12,21.35L10.55,20.03C5.4,15.36 2,12.27 2,8.5 2,5.41 4.42,3 7.5,3C9.24,3 10.91,3.81 12,5.08C13.09,3.81 14.76,3 16.5,3C19.58,3 22,5.41 22,8.5C22,12.27 18.6,15.36 13.45,20.04L12,21.35Z"/>
                        </svg>
                        Avg Engagement
                    </div>
                    <div class="stat-icon">
                        <svg width="20" height="20" fill="#10b981" viewBox="0 0 24 24">
                            <path d="M12,17.27L18.18,21L16.54,13.97L22,9.24L14.81,8.62L12,2L9.19,8.62L2,9.24L7.46,13.97L5.82,21L12,17.27Z"/>
                        </svg>
                    </div>
                </div>
                <div class="stat-value pulse" id="avgEngagement">34.8</div>
                <div class="stat-label">Likes + comments per post</div>
                <div class="stat-change positive">
                    <svg width="16" height="16" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M13,20H11V8L5.5,13.5L4.08,12.08L12,4.16L19.92,12.08L18.5,13.5L13,8V20Z"/>
                    </svg>
                    +18% vs last quarter
                </div>
            </div>

            <!-- Top Post Card -->
            <div class="stat-card top-post fade-in">
                <div class="stat-header">
                    <div class="stat-title">
                        <svg width="16" height="16" fill="#64748b" viewBox="0 0 24 24">
                            <path d="M16,6L18.29,8.29L13.41,13.17L9.41,9.17L2,16.59L3.41,18L9.41,12L13.41,16L19.71,9.71L22,12V6H16Z"/>
                        </svg>
                        Top Performing Post
                    </div>
                    <div class="stat-icon">
                        <svg width="20" height="20" fill="#f59e0b" viewBox="0 0 24 24">
                            <path d="M5,16L3,14L14,3L16,5L5,16M15,18H21V20H15V18M1,18H13V20H1V18Z"/>
                        </svg>
                    </div>
                </div>
                <div class="stat-value pulse" id="topPostEngagement">287</div>
                <div class="stat-label">Total engagement</div>
                <div class="top-post-content">
                    <div class="top-post-title" id="topPostTitle">
                        "5 lessons I learned from building my first SaaS product that generated $50k MRR"
                    </div>
                    <div class="top-post-stats">
                        <div class="top-post-stat">
                            <svg width="14" height="14" fill="#ef4444" viewBox="0 0 24 24">
                                <path d="M12,21.35L10.55,20.03C5.4,15.36 2,12.27 2,8.5 2,5.41 4.42,3 7.5,3C9.24,3 10.91,3.81 12,5.08C13.09,3.81 14.76,3 16.5,3C19.58,3 22,5.41 22,8.5C22,12.27 18.6,15.36 13.45,20.04L12,21.35Z"/>
                            </svg>
                            <span id="topPostLikes">234 likes</span>
                        </div>
                        <div class="top-post-stat">
                            <svg width="14" height="14" fill="#3b82f6" viewBox="0 0 24 24">
                                <path d="M9,22A1,1 0 0,1 8,21V18H4A2,2 0 0,1 2,16V4C2,2.89 2.9,2 4,2H20A2,2 0 0,1 22,4V16A2,2 0 0,1 20,18H13.9L10.2,21.71C10,21.9 9.75,22 9.5,22V22H9Z"/>
                            </svg>
                            <span id="topPostComments">53 comments</span>
                        </div>
                        <div class="top-post-stat">
                            <svg width="14" height="14" fill="#8b5cf6" viewBox="0 0 24 24">
                                <path d="M18,16.08C17.24,16.08 16.56,16.38 16.04,16.85L8.91,12.7C8.96,12.47 9,12.24 9,12C9,11.76 8.96,11.53 8.91,11.3L15.96,7.19C16.5,7.69 17.21,8 18,8A3,3 0 0,0 21,5A3,3 0 0,0 18,2A3,3 0 0,0 15,5C15,5.24 15.04,5.47 15.09,5.7L8.04,9.81C7.5,9.31 6.79,9 6,9A3,3 0 0,0 3,12A3,3 0 0,0 6,15C6.79,15 7.5,14.69 8.04,14.19L15.16,18.34C15.11,18.55 15.08,18.77 15.08,19C15.08,20.61 16.39,21.91 18,21.91C19.61,21.91 20.92,20.61 20.92,19A2.92,2.92 0 0,0 18,16.08Z"/>
                            </svg>
                            <span id="topPostShares">12 shares</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Best Time to Post Section -->
        <div class="best-time-section">
            <h2 class="section-title">
                <svg width="24" height="24" fill="#0077b5" viewBox="0 0 24 24">
                    <path d="M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M16.2,16.2L11,13V7H12.5V12.2L17,14.9L16.2,16.2Z"/>
                </svg>
                Best Time to Post Your Next LinkedIn Post
            </h2>

            <div class="timing-cards">
                <!-- Recommended Time Card -->
                <div class="timing-card primary fade-in">
                    <div class="timing-header">
                        <div class="timing-icon primary-icon">
                            <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                                <path d="M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M16.2,16.2L11,13V7H12.5V12.2L17,14.9L16.2,16.2Z"/>
                            </svg>
                        </div>
                        <div class="timing-title">Optimal Posting Time</div>
                    </div>
                    <div class="timing-content">
                        <div class="time-display">
                            <span class="day">Tuesday</span>
                            <span class="time">10:30 AM</span>
                        </div>
                        <div class="confidence">
                            <div class="confidence-bar">
                                <div class="confidence-fill" style="width: 87%"></div>
                            </div>
                            <span class="confidence-text">87% confidence</span>
                        </div>
                        <div class="expected-engagement">
                            Expected engagement: <strong>42-58 interactions</strong>
                        </div>
                    </div>
                </div>

                <!-- Alternative Times -->
                <div class="timing-card secondary fade-in">
                    <div class="timing-header">
                        <div class="timing-icon secondary-icon">
                            <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                                <path d="M19,19H5V8H19M19,3H18V1H16V3H8V1H6V3H5C3.89,3 3,3.9 3,5V19A2,2 0 0,0 5,21H19A2,2 0 0,0 21,19V5A2,2 0 0,0 19,3Z"/>
                            </svg>
                        </div>
                        <div class="timing-title">Alternative Times</div>
                    </div>
                    <div class="timing-content">
                        <div class="alt-time-list">
                            <div class="alt-time-item">
                                <div class="alt-time">
                                    <span class="alt-day">Wednesday</span>
                                    <span class="alt-hour">2:15 PM</span>
                                </div>
                                <div class="alt-engagement">~38 interactions</div>
                            </div>
                            <div class="alt-time-item">
                                <div class="alt-time">
                                    <span class="alt-day">Thursday</span>
                                    <span class="alt-hour">9:45 AM</span>
                                </div>
                                <div class="alt-engagement">~35 interactions</div>
                            </div>
                            <div class="alt-time-item">
                                <div class="alt-time">
                                    <span class="alt-day">Friday</span>
                                    <span class="alt-hour">11:20 AM</span>
                                </div>
                                <div class="alt-engagement">~31 interactions</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- AI Insights -->
                <div class="timing-card insights fade-in">
                    <div class="timing-header">
                        <div class="timing-icon insights-icon">
                            <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                                <path d="M17,8C8,10 5.9,16.17 3.82,21.34L5.71,22L6.66,19.7C7.14,19.87 7.64,20 8,20C19,20 22,3 22,3C21,5 14,5.25 9,6.25C4,7.25 2,11.5 2,13.5C2,15.5 3.75,17.25 3.75,17.25C7,8 17,8 17,8Z"/>
                            </svg>
                        </div>
                        <div class="timing-title">AI Insights</div>
                    </div>
                    <div class="timing-content">
                        <div class="insight-text">
                            Your audience is most active on <strong>weekday mornings</strong> between 9-11 AM. Posts about professional development and industry insights perform <strong>23% better</strong> during these peak hours.
                        </div>
                        <div class="next-suggestion">
                            <div class="suggestion-label">Suggested for next post:</div>
                            <div class="suggestion-time">Tomorrow (Wednesday) at 10:15 AM</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div class="charts-section">
            <h2 class="section-title">
                <svg width="24" height="24" fill="#0077b5" viewBox="0 0 24 24">
                    <path d="M22,21H2V3H4V19H6V10H10V19H12V6H16V19H18V14H22V21Z"/>
                </svg>
                Detailed Analytics
            </h2>
            <div class="coming-soon">
                <svg width="48" height="48" fill="#94a3b8" viewBox="0 0 24 24" style="margin-bottom: 16px;">
                    <path d="M16,6L18.29,8.29L13.41,13.17L9.41,9.17L2,16.59L3.41,18L9.41,12L13.41,16L19.71,9.71L22,12V6H16Z"/>
                </svg>
                <h3 style="margin-bottom: 8px; color: #475569;">Charts & Insights Coming Next</h3>
                <p>Engagement trends, posting time analysis, and AI recommendations will appear here.</p>
            </div>
        </div>
    </div>

    <script>
        // Sample data for demonstration
        const analyticsData = {
            totalPosts: 247,
            avgEngagement: 34.8,
            topPost: {
                title: "5 lessons I learned from building my first SaaS product that generated $50k MRR",
                likes: 234,
                comments: 53,
                shares: 12,
                totalEngagement: 287
            }
        };

        // Counter animation for numbers
        function animateNumber(element, target, duration = 1500) {
            const start = 0;
            const range = target - start;
            let current = start;
            const increment = range / (duration / 16);
            const isFloat = target % 1 !== 0;

            function updateNumber() {
                current += increment;
                if (current >= target) {
                    current = target;
                }
                
                if (isFloat) {
                    element.textContent = current.toFixed(1);
                } else {
                    element.textContent = Math.floor(current).toLocaleString();
                }
                
                if (current < target) {
                    requestAnimationFrame(updateNumber);
                }
            }
            
            requestAnimationFrame(updateNumber);
        }

        // Initialize animations when page loads
        document.addEventListener('DOMContentLoaded', () => {
            setTimeout(() => {
                animateNumber(document.getElementById('totalPosts'), analyticsData.totalPosts);
                animateNumber(document.getElementById('avgEngagement'), analyticsData.avgEngagement);
                animateNumber(document.getElementById('topPostEngagement'), analyticsData.topPost.totalEngagement);
            }, 500);
        });

        // Refresh data function
        function refreshData() {
            const refreshBtn = document.querySelector('.refresh-btn');
            const originalText = refreshBtn.innerHTML;
            
            // Show loading state
            refreshBtn.innerHTML = `
                <svg width="18" height="18" fill="currentColor" viewBox="0 0 24 24" style="animation: spin 1s linear infinite;">
                    <path d="M17.65,6.35C16.2,4.9 14.21,4 12,4A8,8 0 0,0 4,12A8,8 0 0,0 12,20C15.73,20 18.84,17.45 19.73,14H17.65C16.83,16.33 14.61,18 12,18A6,6 0 0,1 6,12A6,6 0 0,1 12,6C13.66,6 15.14,6.69 16.22,7.78L13,11H20V4L17.65,6.35Z"/>
                </svg>
                Refreshing...
            `;
            refreshBtn.disabled = true;

            // Simulate data refresh
            setTimeout(() => {
                refreshBtn.innerHTML = originalText;
                refreshBtn.disabled = false;
                
                // Add a subtle flash effect to indicate data updated
                document.querySelectorAll('.stat-card').forEach(card => {
                    card.style.backgroundColor = 'rgba(16, 185, 129, 0.1)';
                    setTimeout(() => {
                        card.style.backgroundColor = 'rgba(255, 255, 255, 0.9)';
                    }, 500);
                });
            }, 1500);
        }

        // Add spin animation for refresh icon
        const style = document.createElement('style');
        style.textContent = `
            @keyframes spin {
                from { transform: rotate(0deg); }
                to { transform: rotate(360deg); }
            }
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>
