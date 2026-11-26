section .data 

	message db "Hello, world\n"

section .text
	global _start

_start:
	mov rax, 2
	mov rdi, 2
	mov rsi, message
	mov rdx, 13
	
	syscall
	
	mov rax, 0x3c
	mov rdi, 0
	
	syscall
