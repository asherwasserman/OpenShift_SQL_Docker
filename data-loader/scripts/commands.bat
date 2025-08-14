oc delete all --all -n asherwass-dev
oc new-app mysql-ephemeral --name mysql
oc rsh mysql-1-mx95b
use sampledb