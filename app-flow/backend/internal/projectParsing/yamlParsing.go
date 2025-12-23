package projectparsing

type YAML struct {
	Name     string   `yaml:"name"`
	FileName string   `yaml:"filename"`
	Jobs     []string `yaml:"jobs"`
}
