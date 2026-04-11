@echo off
cl.exe /Zi /EHsc /nologo /I "C:\Program Files (x86)\Microsoft SDKs\MPI\Include" matrix_multiplication.cpp /link /LIBPATH:"C:\Program Files (x86)\Microsoft SDKs\MPI\Lib\x64" msmpi.lib /out:matrix_multiplication.exe
mpiexec -n 8 matrix_multiplication.exe
