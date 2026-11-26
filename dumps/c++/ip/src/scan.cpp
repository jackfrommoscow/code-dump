#include <stdlib.h>
#include <sys/types.h>
#include <sys/socket.h>
#include <unistd.h>
#include <netinet/in.h>
#include <arpa/inet.h>

#include <iostream>
#include <stdio.h>
#include "../include/ip.h"

#define PORT_RANGE 65000

int main(int argc, char** argv)
{
	// Error checking
	if (argc < 2)
	{
		std::cout << "Usage: " << argv[0] << " <ip-address>" << std::endl;
		return 1;
	}
	
	if (!is_ip_address(argv[1]))
	{
		std::cout << "Error: " << argv[1] << " is incorrect ip-address, use the following template:" << argv[0] << " 1.2.3.4" << std::endl;
		return 2;
	}
	
	// Opening a socket
	int network_socket;
	network_socket = socket(AF_INET, SOCK_STREAM, 0);	

	// Checking is the socked opened or not
	if (network_socket < 0)
	{
		printf("Creating the socket failed (%d)\n\n", network_socket);
		exit(EXIT_FAILURE);
	}

	// Fetching the address
	struct sockaddr_in server_address;
	server_address.sin_family = AF_INET;

	if (inet_aton(argv[1], &server_address.sin_addr) == 0) 
	{
	    std::cout << "Error: Invalid IP address format" << std::endl;
	    return 3;
	}

	int connection_status;

	for(int port = 22; port < PORT_RANGE; port++)
	{
		server_address.sin_port = htons(port);
		connection_status = connect(network_socket, (struct sockaddr*) &server_address, sizeof(server_address));
		if(connection_status >= 0)
			printf("Port %d: open\n", port);
	}
	close(network_socket);
	return 0;

}
