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
    }
}
