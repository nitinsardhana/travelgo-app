pipeline {
    agent any

    environment {
        IMAGE_NAME = "travelgo"
        KUBECONFIG = "/tmp/kubeconfig"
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
                cp /var/jenkins_home/.kube/config /tmp/kubeconfig

                sed -i \
                's#https://127.0.0.1:[0-9]*#https://travelgo-control-plane:6443#g' \
                /tmp/kubeconfig

                export KUBECONFIG=/tmp/kubeconfig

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

        stage('Update Deployment Image') {
            steps {
                sh '''
                export KUBECONFIG=/tmp/kubeconfig

                kubectl set image \
                deployment/travelgo-deployment \
                travelgo=${IMAGE_NAME}:${BUILD_NUMBER} \
                --record || true
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                export KUBECONFIG=/tmp/kubeconfig

                kubectl apply -f k8s/
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                export KUBECONFIG=/tmp/kubeconfig

                kubectl rollout status \
                deployment/travelgo-deployment

                kubectl get pods -o wide
                '''
            }
        }
    }
}