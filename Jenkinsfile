pipeline {
    agent any

    environment {
        AWS_REGION        = "us-east-1"
        AWS_ACCOUNT_ID    = "816600798734"
        ECR_REPO          = "${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/ci-cd-app"
        SONAR_PROJECT_KEY = "ci-cd-project"
        K8S_NAMESPACE     = "dev"
        EKS_CLUSTER_NAME  = "ci-cd-eks"
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage("1. Git Checkout") {
            steps {
                git branch: "main",
                    url: "https://github.com/mrcarzy007/ci-cdProjact.git"
                script {
                    env.IMAGE_TAG = env.GIT_COMMIT ? env.GIT_COMMIT.take(7) : env.BUILD_NUMBER
                    env.IMAGE_URI = "${env.ECR_REPO}:${env.IMAGE_TAG}"
                }
            }
        }

        stage('2. SonarQube Analysis & Quality Gate') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    script {
                        def scannerHome = tool 'SonarQubeScanner'
                        sh """
                            ${scannerHome}/bin/sonar-scanner \
                                -Dsonar.projectKey=${env.SONAR_PROJECT_KEY} \
                                -Dsonar.sources=.
                        """
                    }
                }
                timeout(time: 5, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
            }
        }

        stage("3. Docker Build") {
            steps {
                echo "Building image ${env.IMAGE_URI}"
                sh "docker build -t ${env.IMAGE_URI} ."
            }
        }

        stage("4. Trivy Scan") {
            steps {
                echo "Scanning image ${env.IMAGE_URI}"
                sh "trivy image --severity HIGH,CRITICAL --ignore-unfixed --exit-code 1 ${env.IMAGE_URI}"
            }
        }

        stage("5. ECR Push") {
            steps {
                sh """
                    aws ecr get-login-password --region ${env.AWS_REGION} \
                        | docker login --username AWS --password-stdin ${env.AWS_ACCOUNT_ID}.dkr.ecr.${env.AWS_REGION}.amazonaws.com
                    docker push ${env.IMAGE_URI}
                """
            }
        }

        stage('6. Deploy to EKS') {
            steps {
                sh """
                    aws eks update-kubeconfig --region ${AWS_REGION} --name ${EKS_CLUSTER_NAME}
                    sed "s|IMAGE_TAG|${IMAGE_TAG}|g" k8s/deployment.yaml > k8s/deployment.rendered.yaml
                    kubectl apply -f k8s/namespace.yaml
                    kubectl apply -n ${K8S_NAMESPACE} -f k8s/configmap.yaml -f k8s/deployment.rendered.yaml -f k8s/service.yaml
                    kubectl rollout status deployment/ci-cd-app -n ${K8S_NAMESPACE} --timeout=180s
                """
            }
        }
    }

    post {
        always {
            sh "rm -f k8s/deployment.rendered.yaml"
        }
    }
}