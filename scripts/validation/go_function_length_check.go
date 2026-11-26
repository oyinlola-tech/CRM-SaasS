package main

import (
	"fmt"
	"go/ast"
	"go/parser"
	"go/token"
	"os"
	"path/filepath"
)

const maxLines = 80

func main() {
	root := "."
	set := token.NewFileSet()
	failed := false
	err := filepath.WalkDir(root, func(path string, entry os.DirEntry, walkErr error) error {
		if walkErr != nil {
			return walkErr
		}
		if entry.IsDir() {
			switch entry.Name() {
			case ".git", "node_modules", ".venv", "target", "dist", ".next", "deps", "vendor", "_build", "build", ".gradle", ".swiftpm", ".build", ".bazelbsp":
				return filepath.SkipDir
			}
			return nil
		}
		if filepath.Ext(path) != ".go" || filepath.Base(path) == "go_function_length_check.go" {
			return nil
		}
		file, parseErr := parser.ParseFile(set, path, nil, parser.AllErrors)
		if parseErr != nil {
			fmt.Fprintf(os.Stderr, "%s: parse failed: %v\n", path, parseErr)
			failed = true
			return nil
		}
		for _, declaration := range file.Decls {
			function, ok := declaration.(*ast.FuncDecl)
			if !ok || function.Body == nil {
				continue
			}
			lines := set.Position(function.End()).Line - set.Position(function.Pos()).Line + 1
			if lines > maxLines {
				fmt.Fprintf(os.Stderr, "%s:%d: function %s is %d lines (limit %d)\n", path, set.Position(function.Pos()).Line, function.Name.Name, lines, maxLines)
				failed = true
			}
		}
		return nil
	})
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
	if failed {
		os.Exit(1)
	}
}
