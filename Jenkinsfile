pipeline {
    agent any 

    stages {
        stage('Git checkouts'){
            steps {
              echo "This is Our Git Checkout"
              git branch: "main",
                  url: "https://github.com/mrcarzy007/ci-cdProjact.git"
            }
        }
        stage("Docker image create"){
          steps {
             echo "Docker images"
             sh "docker build -t devopsaditya123/cicd:v1 ."
          }
        }
        stage("Docker login and push"){
            steps {
            withCredentials([usernamePassword(credentialsId: "docker-cred", usernameVariable: "USER", passwordVariable: "PASS")])
                {
                    sh 'echo "$PASS" | docker login -u "$USER" --password-stdin'
                     sh 'docker push devopsaditya123/cicd:v1'
                }
            
            }
        }
    }
}