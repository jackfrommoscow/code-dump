section .data

	message db "Hello, world", 0xa
section .text

	global _start

_start:
	mov rax, 1
	mov rdi, 1
	mov rsi, message
	mov rdx, 13
	
	syscall

	mov rax, 0x3c
	mov rdi, 0
	
	syscall	
	
