
pipeline {
    agent {
        label 'python'
    }

    stages {

        stage('Entorno') {
            steps {
                sh 'python3 --version'
                sh 'pip3 --version'
                sh 'pip3 install pytest'
            }
        }

        stage('Descarga') {
            steps {
                git url: 'https://github.com/ESP33themaker/Jenkins-python.git',
                    branch: 'main'
            }
        }

        stage('Ejecutar') {
            steps {
                sh '''
                    python3 -c "import conversiones as cv; print('2.54 cm equivale a', cv.cm_a_pulgadas(2.54), 'pulgada(s)')"
                '''
            }
        }

        stage('Probar') {
            steps {
                sh '''
                    mkdir -p reports
                    python3 -m pytest -v test_conversiones.py --junitxml=reports/results.xml
                '''
            }

            post {
                always {
                    junit 'reports/results.xml'
                }
            }
        }
    }
}
