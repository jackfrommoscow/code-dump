#include <string>
#include <vector>
#define BYTE_SIZE 255
#define IP_LENGTH 4

int split(const std::string message, char der, std::vector<std::string>& destination)
{
	int i = 0;
	int len = 0;
	std::string result = "";

	for(; message[i] != 0; i++)
	{
		if (message[i] == der)
		{
			destination.push_back(result);
			result = "";
			len++;
		}
		else
			result += message[i];
	}
	destination.push_back(result);
	len++;
	return len;
}

int strint(const std::string source)
{
	int result = 0;

	for(int i = 0; source[i] != 0; i++)
	{
		if(source[i] < '0' || source[i] > '9')
			return -1;
		result = result*10 + source[i] - '0';		
	}
	return result;
}

bool is_ip_address(const std::string source)
{
	int len;
	std::vector<std::string> splited_line;

	len = split(source, '.', splited_line);
		
	for(int i = 0; i < len; i++)
	{
		int result = strint(splited_line[i]);
		if(result > BYTE_SIZE || result < 0 || len != IP_LENGTH)
			return false;
	}
	return true;

}

