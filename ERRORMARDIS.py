#!/usr/bin/python2
import sys, re
from StringIO import StringIO
from uncompyle6.main import decompile
import marshal
_name = 'DECODE BY ETHAN'
_name_ = 'ERRORMARDIS'
version = "0.1"
errormardis_error_decompile = "#ERRORMARDIS EXECUTION ENCOUNTERED AN ERROR!!!"

def try_decompile(code_obj):
	if isco(code_obj) == False:
		return code_obj
	paper = StringIO()
	try:
		decompile(None, code_obj, paper)
		return paper.getvalue()
	except Exception as err:
		return errormardis_error_decompile

def save_code(file, string):
	open(file, "w").write(
		string
	)

def _parse(source):
	regex = re.findall("exec(.*)", source)
	amount = len(regex)
	if amount == 0:
		return 4, 0, 4
	_backup = source
	default = {}
	listv = []
	for i, value in enumerate(regex):
		listv.append("try:\n\errormardis_execute_list.append(errormardis_execute%d)\nexcept Exception:\n\terr += 1" % (i))
		key = "exec" + value
		replace = "errormardis_execute%d=%s" % (i, value)
		source = source.replace(key, replace)
	source += "\nerr = 0\errormardis_execute_list = []\n%s" % "\n".join(listv)
	exec(source)
	return mardis_execute_list

def isco(co):
	return hasattr(co, 'co_code')

def fn(x, iter=0):
	if x[-3:] == ".py":
		x = x[:-3]
	y = [x + ".py"]
	if iter:
		for i in range(1, iter):
			v = x + str(i) + ".py"
			y.append(v)
	return y

def view(xxx):
	try:
		return open(xxx).read()
	except Exception:
		print("FILE %s NOT FOUND!" % xxx)
		exit()

def dis(filename, outfile, bysource=None, about=False):
	if about:
		print "# %s TOOLS V%s" % (_name, version)
		print "\n"
	source_code = view(filename)
	if bysource:
		source_code = bysource
	layer = 0
	while True:
		if source_code.count("exec") != 0:
			try:
				codelist = _parse(source_code)
			except Exception:
				print('\nWE GOT AN UNEXPECTED ERROR HERE, PLEASE CHECK THE `%s` FILE TO FIND THE CAUSE OF THE ERROR.' % outfile)
				save_code(
					outfile,
					source_code
				)
				break
			amount = len(codelist)
			suck = []
			err = 0
			if amount > 1:
				print('LAYER%d:\n- GET %s TARGET TO DECOMPILE' % (layer, amount))
			else:
				xxx = codelist[0]
				print("-> DECOMPILING %d" % layer)
			for code_obj in codelist:
				execute = try_decompile(code_obj)
				if execute == errormardis_error_decompile:
					err += 1
				else:
					suck.append(execute)
			amount = len(suck)
			if amount > 1:
				print('- TOTAL %d SUCCESSFULLY DECOMPILED' % len(suck))
				xyz = fn(outfile, iter=amount)
				for file, source in zip(xyz, suck):
					save_code(file, source)
				print('\nDECOMPILATION RESULTS ARE SAVED TO THE FOLLOWING FILE\n- %s' % ('\n- '.join(xyz)))
				break
			else:
				if err > 0:
					print('\nTHE DECOMPILATION PROCESS FAILS AT THIS PHASE.')
					print('CHECK THE %s FILE TO ANALYZE ERRORS' % outfile)
					save_code(outfile, source_code)
					break
				else:
					source_code = suck[0]
		else:
			if layer > 0:
				print('\nDECOMPILATION WAS SUCCESSFULLY, WITH A TOTAL OF %d LAYER. RESULTS WERE SAVED TO FILE `%s`' % (layer, outfile))
				save_code(outfile, source_code)
				break
			else:
				print('DID NOT FIND CODE TO DECOMPILE IN FILE `%s`' % filename)
				break
		layer += 1

def main():
	outfile = "errormardis_result.py"
	if len(sys.argv) < 2:
		print("USAGE: %s [filename|output]" % _name_)
		print("\nfilename = THE FILE YOU WANT TO DECOMPILE ")
		print("output = FOR FILES THAT STORE DECOMPILATION RESULTS, THE DEFAULT IS `%s`" % outfile)
		exit()
	else:
		if len(sys.argv) >= 3:
			outfile = sys.argv[2]
		dis(sys.argv[1], outfile, about=True)

if __name__ == "__main__":
	main()

