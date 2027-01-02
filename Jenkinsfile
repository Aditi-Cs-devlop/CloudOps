
pipeline {
    agent any

    stages {
        stage('Welcome') {
            steps {
                echo 'Welcome to CloudOps!'
            }
        }

        stage('Environment Check') {
            steps {
                echo 'Jenkins is working successfully.'
            }
        }

        stage('Project Information') {
            steps {
                echo 'Project: CloudOps'
                echo 'Technology: Flask, Docker, Ansible, Terraform'
            }
        }

        stage('Application Validation') {
            steps {
                sh '''
                    echo "Checking CloudOps application files..."

                    test -f app/app.py
                    test -f requirements.txt

                    echo "Application files verified successfully!"
                '''
            }
        }

        stage('Python Validation') {
            steps {
                sh '''
                    echo "Checking Python version..."
                    python3 --version

                    echo "Creating Python virtual environment..."
                    python3 -m venv .venv

                    echo "Installing project dependencies..."
                    .venv/bin/python -m pip install -r requirements.txt

                    echo "Checking Python application syntax..."
                    .venv/bin/python -m py_compile app/app.py

                    echo "Python validation completed successfully!"
                '''
            }
        }

        stage('Flask Tests') {
            steps {
                sh '''
                    echo "Running Flask application tests..."
                    .venv/bin/python -m unittest discover -s tests -v
                '''
            }
        }
    }
}

