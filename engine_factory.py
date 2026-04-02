import os, sys, io
import datetime


def _find_installed_psse_minor(base_path, major_version, preferred_minor=None):
    if not os.path.isdir(base_path):
        return None, None

    installed_minors = []
    prefix = f"{major_version}."
    for entry in os.listdir(base_path):
        entry_path = os.path.join(base_path, entry)
        if not os.path.isdir(entry_path) or not entry.startswith(prefix):
            continue
        try:
            installed_minors.append(int(entry.split(".", 1)[1]))
        except (IndexError, ValueError):
            continue

    if not installed_minors:
        return None, None

    installed_minors.sort(reverse=True)
    if preferred_minor is None:
        chosen_minor = installed_minors[0]
    else:
        compatible = [minor for minor in installed_minors if minor <= preferred_minor]
        if not compatible:
            return None, installed_minors
        chosen_minor = compatible[0]

    return chosen_minor, installed_minors

class PSSE(object):
    def __init__(self, bus_size=50000, log_file=None, import_dyntools=False, import_arrbox_accp=False):
        self.log = EngineLog(log_file)
        self.psspy = None
        self.dyntools = None
        self.arrbox = None
        self.bus_size = bus_size

        if not isinstance(import_dyntools, bool):
            raise ValueError("The parameter 'import_dyntools' should be of type 'bool'.")
        self.import_dyntools = import_dyntools

        if not isinstance(import_arrbox_accp, bool):
            raise ValueError("The parameter 'import_arrbox_accp' should be of type 'bool'.")
        self.import_arrbox_accp = import_arrbox_accp

        if not isinstance(self.bus_size, int) or self.bus_size <= 0:
            raise ValueError("The parameter 'bus_size' should be a positive integer.")
        self.bus_size = bus_size

    def finalize_engine_setup(self):
        self.get_psspy()
        self.get_dyntools()
        self.get_arrbox_accp()
        self.start_engine()
        self.write_log_to_file(self.log.log_file)

    def get_psspy(self):
        import psspy
        self.psspy = psspy

    def get_dyntools(self):
        if self.import_dyntools:
            import dyntools
            self.dyntools = dyntools
        del self.import_dyntools

    def get_arrbox_accp(self):
        if self.import_arrbox_accp:
            import arrbox.accc_pp
            self.arrbox = arrbox
        del self.import_arrbox_accp

    def start_engine(self):
        ec = self.psspy.psseinit(self.bus_size)
        if ec != 0:
            raise Exception('Error initializing PSSE engine; Error Code: {}'.format(str(ec)))
        del self.bus_size

    def write_log_to_file(self, log_file):
        self.psspy.psseinit(150000)
        ec = self.psspy.progress_output(islct=2, filarg=log_file, options=[0, 0])
        if ec != 0:
            raise Exception('Error setting PSSE progress output to file: {}; Error Code: {}'.format(log_file, str(ec)))
        ec = self.psspy.prompt_output(islct=2, filarg=log_file, options=[0, 0])
        if ec != 0:
            raise Exception('Error setting PSSE prompt output to file: {}; Error Code: {}'.format(log_file, str(ec)))
        ec = self.psspy.alert_output(islct=2, filarg=log_file, options=[0, 0])
        if ec != 0:
            raise Exception('Error setting PSSE alert output to file: {}; Error Code: {}'.format(log_file, str(ec)))
        ec = self.psspy.report_output(islct=2, filarg=log_file, options=[0, 0])
        if ec != 0:
            raise Exception('Error setting PSSE report output to file: {}; Error Code: {}'.format(log_file, str(ec)))

class PSSE36(PSSE):
    def __init__(self, minor_version=None, bus_size=50000, log_file=None, import_dyntools=False, import_arrbox_accp=False):
        super(PSSE36, self).__init__(bus_size=bus_size, log_file=log_file, import_dyntools=import_dyntools, import_arrbox_accp=import_arrbox_accp)

        if minor_version is not None and minor_version < 0:
            raise Exception('PSSE minor version cannot be negative.')

        base_path = 'C:\\Program Files\\PTI\\PSSE36'
        minor_version, installed_minors = _find_installed_psse_minor(base_path, 36, minor_version)
        sim_path = None if minor_version is None else os.path.join(base_path, '36.{}'.format(str(minor_version)))

        if sim_path is None:
            if installed_minors:
                raise Exception('No compatible PSSE 36 version found on this system. Installed versions: {}.'.format(", ".join('36.{}'.format(v) for v in installed_minors)))
            raise Exception('No compatible PSSE 36 version found on this system.')
        else:
            sys.path.insert(0, sim_path)

        py_major, py_minor = sys.version_info[:2]
        if py_major != 3 or (py_minor not in [14, 13, 12]):
            raise Exception('PSSE 36 does not support Python {}.{}.'.format(py_major, py_minor))
        if py_minor == 14:
            psspy_directory = sim_path + r'\PSSPY314'
        elif py_minor == 13:
            psspy_directory = sim_path + r'\PSSPY313'
        elif py_minor == 12:
            psspy_directory = sim_path + r'\PSSPY312'
        else:
            psspy_directory = None

        if psspy_directory is None:
            raise Exception('No compatible PSSPY directory found for Python version {}.{}.'.format(py_major, py_minor))
        else:
            sys.path.insert(0, psspy_directory)

        os.environ['PATH'] = sim_path + os.pathsep + os.environ['PATH']

        os.add_dll_directory(psspy_directory)
        os.add_dll_directory(sim_path)

        if minor_version == 4:
            import psse3604
        elif minor_version == 3:
            import psse3603
        elif minor_version == 2:
            import psse3602
        elif minor_version == 1:
            import psse3601
        else:
            import psse36

        self.finalize_engine_setup()

        print('PSSE 36.{} environment set up successfully.'.format(str(minor_version)))


class PSSE35(PSSE):
    def __init__(self, minor_version=None, bus_size=50000, log_file=None, import_dyntools=False, import_arrbox_accp=False):
        super(PSSE35, self).__init__(bus_size=bus_size, log_file=log_file, import_dyntools=import_dyntools, import_arrbox_accp=import_arrbox_accp)

        if minor_version is not None and minor_version < 0:
            raise Exception('PSSE minor version cannot be negative.')

        base_path = 'C:\\Program Files\\PTI\\PSSE35'
        minor_version, installed_minors = _find_installed_psse_minor(base_path, 35, minor_version)
        sim_path = None if minor_version is None else os.path.join(base_path, '35.{}'.format(str(minor_version)))

        if sim_path is None:
            if installed_minors:
                raise Exception('No compatible PSSE 35 version found on this system. Installed versions: {}.'.format(", ".join('35.{}'.format(v) for v in installed_minors)))
            raise Exception('No compatible PSSE 35 version found on this system.')
        else:
            sys.path.insert(0, sim_path)

        py_major, py_minor = sys.version_info[:2]
        if py_major != 3 or (py_minor not in [11, 9, 8, 7]):
            raise Exception('PSSE 35 does not support Python {}.{}.'.format(py_major, py_minor))
        if py_minor == 11:
            psspy_directory = sim_path + r'\PSSPY311'
        elif py_minor == 9:
            psspy_directory = sim_path + r'\PSSPY39'
        elif py_minor == 8:
            psspy_directory = sim_path + r'\PSSPY38'
        elif py_minor == 7:
            psspy_directory = sim_path + r'\PSSPY37'
        else:
            psspy_directory = None

        if psspy_directory is None:
            raise Exception(
                'No compatible PSSPY directory found for Python version {}.{}.'.format(py_major, py_minor))
        else:
            sys.path.insert(0, psspy_directory)

        os.environ['PATH'] = sim_path + os.pathsep + os.environ['PATH']

        os.add_dll_directory(psspy_directory)
        os.add_dll_directory(sim_path)

        if minor_version == 6:
            import psse3506
        elif minor_version == 5:
            import psse3505
        elif minor_version == 4:
            import psse3504
        elif minor_version == 3:
            import psse3503
        elif minor_version == 2:
            import psse3502
        elif minor_version == 1:
            import psse3501
        else:
            import psse35

        self.finalize_engine_setup()

        print('PSSE 35.{} environment set up successfully.'.format(str(minor_version)))

class PSSE33(PSSE):
    def __init__(self, bus_size=50000, log_file=None, import_dyntools=False, import_arrbox_accp=False):
        super(PSSE33, self).__init__(bus_size=bus_size, log_file=log_file, import_dyntools=import_dyntools, import_arrbox_accp=import_arrbox_accp)

        sim_path = r'C:\Program Files (x86)\PTI\PSSE33'

        if not os.path.exists(sim_path):
            raise Exception('PSSE 33 not found on this system.')

        py_major, py_minor = sys.version_info[:2]
        if py_major != 2 or (py_minor not in [7]):
            raise Exception('PSSE 33 does not support Python {}.{}.'.format(py_major, py_minor))
        else:
            psspy_directory = sim_path + r'\PSSPY27'

        sys.path.insert(0, sim_path)
        sys.path.insert(0, psspy_directory)
        sys.path.insert(0, os.path.join(sim_path, 'PSSBIN'))
        sys.path.insert(0, os.path.join(sim_path, 'PSSLIB'))

        import psse33
        import psspy

        self.finalize_engine_setup()

        print('PSSE 33 environment set up successfully.')


class EngineLog:
    def __init__(self, log_file):
        def read_file_func(file_path, encoding='utf-8'):
            if sys.version_info[0] == 3:
                f = open(file_path, 'r', newline='', encoding=encoding, errors='replace')
            else:
                f = open(file_path, 'rb')
            return f

        if log_file is None or not isinstance(log_file, str) or not os.path.splitext(log_file)[1]:
            self.log_file = os.path.join(os.getcwd(), 'psse.engine.log')
            print("No valid log file provided. Using default log file at: {}".format(self.log_file))
        else:
            self.log_file = log_file

        with open(self.log_file, 'w'):
            pass
        self.log_stream = read_file_func(self.log_file)

    def get_reader(self):
        return self.StringReader(self.log_stream)

    def close_stream(self):
        if self.log_stream:
            self.log_stream.close()

    class StringReader:
        def __init__(self, stream):
            self.stream = stream
            # Forward the stream to the current location to skip any old updates -
            # this is necessary when using a mere reader
            stream_pos = stream.tell()
            stream.seek(0, io.SEEK_END)  # it seems py27 does not properly return the new position
            self.stream_location = stream.tell()  # That is why we split into 2 calls
            stream.seek(stream_pos, io.SEEK_SET)

        def read(self):
            self.stream.seek(self.stream_location)
            content = self.stream.read()
            self.stream_location = self.stream.tell()  # This is not async safe
            return content


class logger():

    def __init__(self, projectname):
        now = datetime.datetime.now()
        timestamp = now.strftime("%Y%m%d_%H%M%S")
        self.log_file = open(f"{timestamp}_{projectname}.log", 'w', encoding='utf-8')

    def INFO(self, message):
        self.log_file.write('INFO_ {}'.format(message) + '\n')
        self.log_file.flush()

    def WARN(self, message):
        self.log_file.write('WARN_ {}'.format(message) + '\n')
        self.log_file.flush()

    def ERROR(self, message):
        self.log_file.write('ERROR_ {}'.format(message) + '\n')
        self.log_file.flush()

    def FATAL(self, message):
        self.log_file.write('FATAL_ {}'.format(message) + '\n')
        self.log_file.flush()


    def close(self):
        self.log_file.close()





