// CI/CD pipeline for the Student Academic Platform
pipeline {
    agent any
    environment {
        DOCKER_IMAGE_NAME = 'student-academic-platform'
        IMAGE_TAG = "v1.${BUILD_NUMBER}"
    }
    stages {
        stage('SCM Checkout') {
            steps { checkout scm }
        }
        stage('Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        stage('Lint') {
            steps {
                sh '. venv/bin/activate && flake8 app/ database/ --count --select=E9,F63,F7,F82 --show-source --statistics'
            }
        }
        stage('Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    mkdir -p reports
                    pytest -v --cov=app --junitxml=reports/test-results.xml tests/
                '''
            }
        }
        stage('Docker Build') {
            steps {
                sh 'docker build -t ${DOCKER_IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }
        stage('Deploy to Minikube') {
            steps {
                sh '''
                    docker save ${DOCKER_IMAGE_NAME}:${IMAGE_TAG} | docker exec -i minikube docker load
                    sed -i "s|image: ${DOCKER_IMAGE_NAME}:.*|image: ${DOCKER_IMAGE_NAME}:${IMAGE_TAG}|" k8s/deployment.yaml
                    kubectl apply -f k8s/
                    kubectl rollout status deployment/student-deployment --timeout=90s
                '''
            }
        }
    }
    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/test-results.xml'
            cleanWs notFailBuild: true
        }
    }
}
