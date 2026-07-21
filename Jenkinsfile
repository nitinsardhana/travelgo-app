pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Show Files') {
            steps {
                sh 'pwd'
                sh 'ls -la'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t travelgo:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Deploy Container') {
            steps {
                sh '''
                    docker rm -f travelgo-app || true

                    docker run -d \
                        --name travelgo-app \
                        -p 5001:5000 \
                        travelgo:${BUILD_NUMBER}
                '''
            }
        }
    }
}