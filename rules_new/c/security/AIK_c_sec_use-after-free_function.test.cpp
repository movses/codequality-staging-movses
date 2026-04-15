void test1(){
	char* string = malloc(100);
	free(string);
	string = f1();
	// ok: AIK_c_sec_use-after-free_function
	puts(string);
}

void test2(){
	char* string = malloc(100);
	free(string);
	// ruleid: AIK_c_sec_use-after-free_function
	puts(string);
}
