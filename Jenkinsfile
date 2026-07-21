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

        stage('Deploy') {
            steps {
                sh '''
                kubectl apply -f k8s/

                kubectl set image \
                deployment/travelgo-deployment \
                travelgo=${IMAGE_NAME}:${BUILD_NUMBER} || true
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                kubectl rollout status \
                deployment/travelgo-deployment

                kubectl get deployments
                kubectl get rs
                kubectl get pods -o wide
                kubectl get svc
                '''
            }
        }
    }

    post {
        success {
            echo 'Deployment Successful'
        }

        failure {
            echo 'Deployment Failed'
        }
    }
}