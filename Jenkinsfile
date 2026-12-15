
pipeline {
    agent any

    environment {
        IMAGE_NAME = "mrpopr4"
        CONTAINER_STAGING = "mrpopr4-staging"
        CONTAINER_PRODUCTION = "mrpopr4-production"
    }

    stages {

        stage('Build') {
            steps {
                echo 'Building Docker image...'

                sh '''
                    docker build \
                    -t ${IMAGE_NAME}:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running application tests...'

                sh '''
                    docker run --rm \
                    ${IMAGE_NAME}:${BUILD_NUMBER} \
                    python -m pytest -v
                '''
            }
        }

        stage('Deploy to Staging') {
            steps {
                echo 'Deploying application to Staging...'

                sh '''
                    docker rm -f ${CONTAINER_STAGING} || true

                    docker run -d \
                    --name ${CONTAINER_STAGING} \
                    -p 5001:5000 \
                    ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Check Staging') {
            steps {
                echo 'Checking Staging application...'

                sh '''
                    for i in $(seq 1 15); do
                        if docker exec ${CONTAINER_STAGING} \
                        python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"
                        then
                            echo "Staging is working!"
                            exit 0
                        fi

                        sleep 2
                    done

                    echo "Staging health check failed!"
                    exit 1
                '''
            }
        }

        stage('Approval') {
            steps {
                input message: 'Deploy MrpoPr4 to Production?',
                      ok: 'Approve deployment'
            }
        }

        stage('Deploy to Production') {
            steps {
                echo 'Deploying application to Production...'

                sh '''
                    docker rm -f ${CONTAINER_PRODUCTION} || true

                    docker run -d \
                    --name ${CONTAINER_PRODUCTION} \
                    -p 5002:5000 \
                    ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

    }

    post {
        success {
            echo 'CI/CD pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD pipeline failed!'
        }
    }
}
