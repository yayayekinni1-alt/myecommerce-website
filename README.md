This is a three tier application that I built. 

It has a docker compose file

cd to the folder where docker file and docker compose file are

pass this argument <docker compose --build>

wait for it to build 

then <docker-compose up>


access it on port 5005 on your local system make sure the port is free. otherwise delete any container that is running on that port before passing the argument above!!! access it here <http://localhost.com:5005>


if you are using a virtual machine clone it and do as I said above. make sure you set the inbound rule to listen to port 5005. <http://<public-ip>:5005> 
