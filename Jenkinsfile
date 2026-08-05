@Library('travelgo-shared-library') _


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

        stage('Debug Branch') {
            steps {
                echo "BRANCH_NAME = ${env.BRANCH_NAME}"
                echo "GIT_BRANCH  = ${env.GIT_BRANCH}"

                sh '''
                echo "===== Environment Variables ====="
                env | sort | grep -E "BRANCH|GIT"
                '''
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

            when {
                expression {
                    return env.GIT_BRANCH?.contains("main")
                }
            }

            steps {
                sh '''
                kind load docker-image \
                ${IMAGE_NAME}:${BUILD_NUMBER} \
                --name travelgo
                '''
            }
        }

        stage('Approval') {

            when {
                expression {
                    return env.GIT_BRANCH?.contains("main")
                }
            }

            steps {
                timeout(time: 1, unit: 'HOURS') {

                    input(
                        message: 'Deploy TravelGo to Kubernetes?',
                        ok: 'Deploy'
                    )
                }
            }
        }

        stage('Deploy Using Helm') {

            when {
                expression {
                    return env.GIT_BRANCH?.contains("main")
                }
            }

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

            when {
                expression {
                    return env.GIT_BRANCH?.contains("main")
                }
            }

            steps {
                sh '''
                kubectl rollout status deployment/travelgo-deployment

                echo "===== Deployments ====="
                kubectl get deployments

                echo "===== ReplicaSets ====="
                kubectl get rs

                echo "===== Pods ====="
                kubectl get pods -o wide

                echo "===== Services ====="
                kubectl get svc
                '''
            }
        }
    }

    post {

        success {
            echo 'TravelGo Pipeline Successful 🚀'
        }

        failure {
            echo 'TravelGo Pipeline Failed ❌'
        }

        always {
            cleanWs()
        }
    }
}