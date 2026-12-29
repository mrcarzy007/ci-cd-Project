pipeline {
    agent any

    environment{
       AWS_REGION        = "us-east-1"
        AWS_ACCOUNT_ID    = "816600798734"
        ECR_REPO          = "${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/ci-cd-app"
        SONAR_PROJECT_KEY = "ci-cd-project" 
    }
    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage("1. Git Checkout"){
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
        stage("3 Docker build"){
            steps{
               echo "Docker build image"
               sh "docker build -t ${env.IMAGE_URL} ."
            }
        }
        stage("4 Trivy Scan"){
            steps {
                echo "trivy scan"
                sh "trivy image --severity HIGH,CRITICAL --ignore-unfixed --exit-code 1 ${env.IMAGE_URI}"
            }
        }
        stage("5. ECR Push"){
          steps{
            sh """
             aws ecr get-login-password --region ${env.AWS_REGION} \
                        | docker login --username AWS --password-stdin ${env.AWS_ACCOUNT_ID}.dkr.ecr.${env.AWS_REGION}.amazonaws.com
                    docker push ${env.IMAGE_URI}
                    """
          }
        }
    }
}