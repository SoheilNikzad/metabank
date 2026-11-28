"""Generate the private, isolated scanner read-probe configuration from upstream."""
import pathlib,sys,yaml
src=pathlib.Path(sys.argv[1]); dest=pathlib.Path(sys.argv[2])
d=yaml.safe_load(src.read_text())
d['spring'].pop('config',None)
d['spring']['cloud']['vault']={'enabled':False}
dest.write_text(yaml.safe_dump(d,sort_keys=False))
