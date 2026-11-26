#include <iostream>

class Server
{
	int Server(const char* message){
		std::cout << message << std::endl;
		return 0;
	}
}

int main()
{
	Server host("Hello, world");
	return 0;
}
