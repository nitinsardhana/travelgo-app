pipeline {
    agent any

    environment {
        IMAGE_NAME = "travelgo"
        KUBECONFIG = "/var/jenkins_home/kubeconfig"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Configure Kubeconfig') {
            steps {
                sh '''
                cp /var/jenkins_home/.kube/config \
                /var/jenkins_home/kubeconfig

                sed -i \
                's#https://127.0.0.1:[0-9]*#https://travelgo-control-plane:6443#g' \
                /var/jenkins_home/kubeconfig

                kubectl get nodes
                '''
            }
        }

        stage('SonarQube Analysis') {
            steps {
                script {
                    def scannerHome = tool 'sonar-scanner'

                    withSonarQubeEnv('sonarqube') {
                        sh """
                        ${scannerHome}/bin/sonar-scanner
                        """
                    }
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                docker build \
                -t ${IMAGE_NAME}:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Load Image Into Kind') {
            steps {
                sh '''
                kind load docker-image \
                ${IMAGE_NAME}:${BUILD_NUMBER} \
                --name travelgo
                '''
            }
        }

        stage('Deploy Using Helm') {
            steps {
                sh '''
                helm upgrade \
                --install travelgo \
                ./travelgo-chart \
                --set image.tag=${BUILD_NUMBER}
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                kubectl rollout status deployment/travelgo-deployment

                echo "========================"
                echo "Deployments"
                kubectl get deployments

                echo "========================"
                echo "ReplicaSets"
                kubectl get rs

                echo "========================"
                echo "Pods"
                kubectl get pods -o wide

                echo "========================"
                echo "Services"
                kubectl get svc
                '''
            }
        }
    }

    post {

        success {
            echo 'TravelGo Deployment Successful 🚀'
        }

        failure {
            echo 'Pipeline Failed ❌'
        }

        always {
            cleanWs()
        }
    }
}